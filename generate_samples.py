"""
Generate Sample QR Code Images for Testing
Run this script to create sample safe and unsafe QR codes
"""

import qrcode
import os

# Create directories
os.makedirs('sample_qr_codes/safe', exist_ok=True)
os.makedirs('sample_qr_codes/unsafe', exist_ok=True)

# Safe URLs
safe_urls = [
    ('whatsapp.png', 'https://wa.me/1234567890'),
    ('google.png', 'https://www.google.com'),
    ('phonepe.png', 'https://phonepe.com/payment'),
    ('paytm.png', 'https://paytm.com'),
    ('youtube.png', 'https://www.youtube.com'),
    ('amazon.png', 'https://www.amazon.in'),
]

# Unsafe URLs
unsafe_urls = [
    ('url_shortener.png', 'http://bit.ly/malicious123'),
    ('ip_address.png', 'http://192.168.1.100/login'),
    ('suspicious_tld.png', 'http://secure-bank-login.tk'),
    ('phishing.png', 'http://paypal-verify@malicious.com'),
    ('long_url.png', 'http://very-long-suspicious-url-that-might-be-phishing-attempt.com/login/verify/account/security/update'),
]

print("Generating SAFE QR Codes...")
for filename, url in safe_urls:
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    filepath = f'sample_qr_codes/safe/{filename}'
    img.save(filepath)
    print(f"[SAFE] Created: {filepath} -> {url}")

print("\nGenerating UNSAFE QR Codes...")
for filename, url in unsafe_urls:
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    filepath = f'sample_qr_codes/unsafe/{filename}'
    img.save(filepath)
    print(f"[UNSAFE] Created: {filepath} -> {url}")

print("\n[SUCCESS] Sample QR codes generated successfully!")
print("\nFolders created:")
print("  - sample_qr_codes/safe/   (6 safe QR codes)")
print("  - sample_qr_codes/unsafe/ (5 unsafe QR codes)")

