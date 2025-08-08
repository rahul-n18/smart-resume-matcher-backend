# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.x.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please report it responsibly:

1. **Do NOT** open a public issue
2. Email the maintainer directly with details
3. Include steps to reproduce the vulnerability
4. Allow reasonable time for a fix before public disclosure

## Security Features

This application implements several security measures:

### Rate Limiting
- 5 requests per minute per IP address
- Prevents abuse and DoS attacks

### Input Validation
- Maximum text length limits (10,000 characters)
- Script tag filtering to prevent XSS
- Pydantic validation on all inputs

### Security Headers
- X-Content-Type-Options: nosniff
- X-Frame-Options: DENY
- X-XSS-Protection: 1; mode=block
- Strict-Transport-Security (HSTS)
- Referrer-Policy: no-referrer

### CORS Configuration
- Restricted to specific origins (configure for your domain)
- Limited to POST method only
- Specific headers allowed

### Data Privacy
- No data persistence - all processing is in-memory
- No logging of sensitive user data
- Data is discarded immediately after processing

## Deployment Security

When deploying this application:

1. **Always use HTTPS** in production
2. **Configure CORS** properly for your frontend domain
3. **Implement authentication** (JWT/OAuth2 placeholder provided)
4. **Monitor logs** for suspicious activity
5. **Keep dependencies updated** (use `pip-audit` for vulnerability scanning)
6. **Set environment variables** properly
7. **Enable HTTPS redirect** middleware in production

## Dependencies

This project uses `pip-audit` to scan for known vulnerabilities in dependencies. Run:

```bash
pip-audit
```

## Configuration Security

- Never commit `.env` files or secrets to version control
- Use environment variables for sensitive configuration
- Rotate secrets regularly
- Use least privilege principles for database/API access

## Misuse Prevention

This application is designed for legitimate resume analysis. Misuse includes:

- Bulk processing of personal data without consent
- Using for unauthorized data collection
- Bypassing rate limits
- Attempting to extract or store user data
- Using for malicious purposes

Users found to be misusing this service may be blocked.