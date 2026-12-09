"""
Quick Test Script for QR Code Security Scanner
Run this to test the detection system without the web interface
"""

import re
from urllib.parse import urlparse

# Suspicious patterns in URLs
SUSPICIOUS_PATTERNS = [
    r'bit\.ly', r'tinyurl', r'goo\.gl',  # URL shorteners
    r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}',  # IP addresses
    r'@',  # @ symbol in URL (phishing technique)
    r'https?://[^/]*-[^/]*-[^/]*-',  # Multiple hyphens (suspicious)
    r'\.tk$|\.ml$|\.ga$|\.cf$|\.gq$',  # Free suspicious TLDs
]

# Trusted domains whitelist
TRUSTED_DOMAINS = [
    'whatsapp.com', 'wa.me', 'chat.whatsapp.com',
    'phonepe.com', 'phonpe.com',
    'paytm.com', 'paytmbank.com',
    'google.com', 'youtube.com', 'gmail.com',
    'facebook.com', 'fb.com', 'instagram.com',
    'amazon.com', 'amazon.in',
    'flipkart.com',
    'upi.com', 'npci.org.in',
    'gov.in', 'nic.in',
    'microsoft.com', 'apple.com',
    'twitter.com', 'x.com',
    'linkedin.com',
    'wikipedia.org',
]

def check_url_safety(url):
    """Test URL safety checker"""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()

        # Remove www. prefix
        if domain.startswith('www.'):
            domain = domain[4:]

        # Check if domain is in trusted list
        for trusted in TRUSTED_DOMAINS:
            if domain == trusted or domain.endswith('.' + trusted):
                return {
                    'status': 'safe',
                    'type': 'benign',
                    'confidence': 99.0,
                    'reason': f'Trusted domain: {trusted}',
                    'color': 'GREEN'
                }

        # Check for suspicious patterns
        suspicious_score = 0
        suspicious_reasons = []

        for pattern in SUSPICIOUS_PATTERNS:
            if re.search(pattern, url, re.IGNORECASE):
                suspicious_score += 20
                suspicious_reasons.append(f'Suspicious pattern: {pattern}')

        # Check URL length
        if len(url) > 100:
            suspicious_score += 10
            suspicious_reasons.append('Unusually long URL')

        # Check for excessive subdomains
        subdomain_count = domain.count('.')
        if subdomain_count > 3:
            suspicious_score += 15
            suspicious_reasons.append(f'Too many subdomains ({subdomain_count})')

        # Final decision
        if suspicious_score >= 40:
            return {
                'status': 'suspicious',
                'type': 'phishing',
                'confidence': min(suspicious_score, 85.0),
                'reason': '; '.join(suspicious_reasons),
                'color': 'RED'
            }
        elif suspicious_score >= 20:
            return {
                'status': 'warning',
                'type': 'potentially suspicious',
                'confidence': 60.0,
                'reason': '; '.join(suspicious_reasons),
                'color': 'YELLOW'
            }
        else:
            return {
                'status': 'safe',
                'type': 'benign',
                'confidence': 75.0,
                'reason': 'No suspicious patterns detected',
                'color': 'GREEN'
            }

    except Exception as e:
        return {
            'status': 'error',
            'type': 'unknown',
            'confidence': 0,
            'reason': f'Error: {str(e)}',
            'color': 'GRAY'
        }

# Test URLs
test_urls = [
    # Safe URLs
    "https://wa.me/1234567890",
    "https://www.whatsapp.com/",
    "https://phonepe.com/payment",
    "https://www.google.com/search?q=test",
    "https://www.gov.in/",
    "https://paytm.com/",

    # Suspicious URLs
    "http://bit.ly/xyz123",
    "http://192.168.1.1/login",
    "http://secure-bank-login.tk",
    "http://paypal-verify@malicious.com",
    "http://very-long-suspicious-url-that-might-be-phishing.com/login/verify/account/security/update/now",
]

if __name__ == "__main__":
    print("=" * 80)
    print("QR CODE SECURITY SCANNER - TEST SCRIPT")
    print("=" * 80)
    print()

    for url in test_urls:
        result = check_url_safety(url)
        print(f"URL: {url}")
        print(f"Status: {result['color']} - {result['type'].upper()}")
        print(f"Confidence: {result['confidence']:.1f}%")
        print(f"Reason: {result['reason']}")
        print("-" * 80)
        print()

    print("=" * 80)
    print("TEST COMPLETED")
    print("=" * 80)
