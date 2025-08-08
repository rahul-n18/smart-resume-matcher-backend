# Resume-Job Description Match Backend

## Introduction:

I created a chrome extension that can Analyze your resume and the help you improve key things comparing with Job description:
Link: https://chromewebstore.google.com/detail/ebgnaogdbghninpjmgnbgcnglolpngce?utm_source=item-share-cb

<img width="800" height="600" alt="ss2" src="https://github.com/user-attachments/assets/5f025622-666e-47af-85e0-70d552db3b0f" />
<img width="800" height="600" alt="ss3" src="https://github.com/user-attachments/assets/f327f90a-5a73-4c18-9921-f6b400a9260e" />

For complete transparency, I’ve also made the backend open source so here is the backend repo :)

A secure FastAPI backend service that analyzes the compatibility between resumes and job descriptions using TF-IDF vectorization and cosine similarity.

## 🔒 Privacy & Security

- **No data storage**: All processing is done in-memory, data is discarded after analysis
- **Rate limiting**: 5 requests per minute per IP
- **Input validation**: XSS protection and content length limits
- **Security headers**: HSTS, X-Frame-Options, Content-Type-Options
- **Vulnerability scanning**: Dependencies scanned with pip-audit

## 🚀 Features

- Resume-JD similarity matching using TF-IDF and cosine similarity
- Keyword extraction and missing skill identification
- CORS configuration for secure frontend integration
- Comprehensive security middleware
- Rate limiting and error handling

## 📋 Prerequisites

- Python 3.8+
- pip

## 🛠️ Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd resume-app-backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Download NLTK data:
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

## 🚀 Running the Application

### Development
```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### Production
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

## 📡 API Endpoints

### POST /match_resume
Analyzes compatibility between resume and job description.

**Request Body:**
```json
{
  "resume": "Your resume text here...",
  "jd": "Job description text here..."
}
```

**Response:**
```json
{
  "match_percentage": 75.5,
  "missing_keywords": ["python", "docker"],
  "suggestion": "✅ Good chances of being shortlisted."
}
```

### GET /privacy
Returns privacy policy information.

## 🔧 Configuration

### CORS Setup
Update `app.py` line 72 to configure allowed origins:
```python
allow_origins=["https://your-frontend-domain.com"]
```

### Authentication (Optional)
Implement JWT/OAuth2 in the `get_current_user` function (line 99) for additional security.

### Rate Limiting
Adjust rate limits in line 135:
```python
@limiter.limit("5/minute")  # Modify as needed
```

## 🛡️ Security

Please read [SECURITY.md](SECURITY.md) for:
- Security features overview
- Vulnerability reporting
- Deployment security guidelines
- Misuse prevention measures

## 📦 Dependencies

- **FastAPI**: Web framework
- **scikit-learn**: Machine learning for TF-IDF and similarity
- **nltk**: Natural language processing
- **slowapi**: Rate limiting
- **pip-audit**: Dependency vulnerability scanning

## 🔍 Vulnerability Scanning

Run security audit on dependencies:
```bash
pip-audit
```

## 📝 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| NLTK_DATA | Path to NLTK data directory | ./nltk_data |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Run security scans: `pip-audit`
4. Ensure all tests pass
5. Submit a pull request

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

## ⚠️ Disclaimer

This tool is for legitimate resume analysis purposes only. Users are responsible for:
- Obtaining proper consent for data processing
- Complying with applicable privacy laws
- Using the service ethically and legally

The maintainers are not responsible for misuse of this software.
