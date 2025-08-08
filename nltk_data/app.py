import os
import nltk
import logging
from fastapi import FastAPI, Request, status, HTTPException, Depends
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from pydantic import BaseModel, Field, validator
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from typing import Optional
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# Set and use NLTK data path
nltk_data_path = os.getenv("NLTK_DATA", os.path.join(os.getcwd(), "nltk_data"))
nltk.data.path.append(nltk_data_path)
nltk.download('punkt_tab')

# Ensure NLTK resources are available

def ensure_nltk_resources(resources):
    for resource in resources:
        try:
            if resource == "punkt":
                nltk.data.find("tokenizers/punkt")
            elif resource == "stopwords":
                nltk.data.find("corpora/stopwords")
            elif resource == "wordnet":
                nltk.data.find("corpora/wordnet")
            else:
                nltk.data.find(resource)
        except LookupError:
            nltk.download(resource, download_dir=nltk_data_path)

ensure_nltk_resources(["punkt", "stopwords", "wordnet"])

# Secure logging configuration
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
logger = logging.getLogger(__name__)

# Security headers middleware
class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        response.headers['Strict-Transport-Security'] = 'max-age=63072000; includeSubDomains; preload'
        response.headers['Referrer-Policy'] = 'no-referrer'
        return response

# Now import corpora
from nltk.corpus import stopwords

# Initialize FastAPI app
app = FastAPI()

# Add security headers middleware
app.add_middleware(SecurityHeadersMiddleware)

# Add CORS middleware (restrict in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Required for Chrome extension - mitigated by rate limiting and input validation
    allow_credentials=True,
    allow_methods=["POST"],
    allow_headers=["content-type", "authorization"],
)

# Set up rate limiter (e.g., 5 requests per minute per IP)
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"error": "Rate limit exceeded. Please try again later."}
    )

# Global error handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled error: {exc}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": "Internal server error"},
    )

# Placeholder for authentication dependency
def get_current_user(request: Request):
    # TODO: Implement JWT/OAuth2 authentication
    # Raise HTTPException(status_code=401) if not authenticated
    return "anonymous"

# Request model with validation
class JDResume(BaseModel):
    resume: str = Field(..., min_length=30, max_length=10000)
    jd: str = Field(..., min_length=30, max_length=10000)

    @validator('resume', 'jd')
    def no_script_tags(cls, v):
        if '<script' in v.lower():
            raise ValueError('Input contains forbidden content')
        return v

# TF-IDF based similarity

def calculate_match_percentage(text1: str, text2: str) -> float:
    vect = TfidfVectorizer().fit_transform([text1, text2])
    return cosine_similarity(vect)[0, 1] * 100

# Keyword extraction
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words("english"))

def extract_key_terms(text: str) -> set:
    tokens = word_tokenize(text.lower())
    return {
        lemmatizer.lemmatize(word)
        for word in tokens
        if word.isalpha() and word not in stop_words
    }

# API endpoint
@app.post("/match_resume")
@limiter.limit("5/minute")  # Adjust as needed
async def match_resume(
    request: Request,
    payload: JDResume,
    user: str = Depends(get_current_user)
):
    # Transparency: We do NOT store or persist any resume or job description data.
    # All processing is in-memory and data is discarded after response.
    resume_text, jd_text = payload.resume.strip(), payload.jd.strip()

    if not resume_text or not jd_text:
        return {"error": "Need both resume and job description"}

    match_pct = calculate_match_percentage(resume_text, jd_text)
    resume_terms = extract_key_terms(resume_text)
    jd_terms = extract_key_terms(jd_text)
    missing_terms = list(jd_terms - resume_terms)

    if match_pct >= 70:
        suggestion = "✅ Good chances of being shortlisted."
    elif match_pct >= 40:
        suggestion = "⚠️ Good match, consider improvements."
        if missing_terms:
            suggestion += f" Missing: {', '.join(missing_terms)}"
    else:
        suggestion = "❌ Poor match."
        if missing_terms:
            suggestion += f" Missing: {', '.join(missing_terms)}"

    # Do not log or return sensitive data
    return {
        "match_percentage": round(match_pct, 2),
        "missing_keywords": missing_terms,
        "suggestion": suggestion
    }

# Privacy endpoint
@app.get("/privacy")
async def privacy():
    return {
        "privacy": "Your resume and job description are sent securely to our backend for analysis. We do not store, log, or share your data. All processing is done in-memory and your data is discarded immediately after analysis."
    }

