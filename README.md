# QR Code Security Scanner

A simple Django web application that scans QR codes and detects if they are **SAFE** or **UNSAFE**.

## Features

- **Simple Output**: Shows only SAFE or UNSAFE
- **Real-time Detection**: Uses URLhaus malware database (free API)
- **Trusted Domains**: Pre-configured whitelist of safe domains
- **Pattern Detection**: Identifies suspicious URL patterns
- **Sample QR Codes**: Includes test images for safe and unsafe URLs

## Quick Start

### 1. Install Dependencies

```bash
cd "C:\Users\reddy\OneDrive\Desktop\QR_detection"
pip install -r requirements.txt
```

### 2. Setup Database

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Run Server

```bash
python manage.py runserver
```

### 4. Access Application

Open browser: **http://127.0.0.1:8000/**

## Default Login

- **Admin**: admin / admin
- **Users**: Register new account

## How It Works

1. Upload QR code image
2. System extracts URL from QR code
3. Checks against:
   - Trusted domain whitelist (WhatsApp, PhonePe, Google, etc.)
   - URLhaus malware database
   - Suspicious URL patterns
   - URL structure analysis
4. Shows result: **SAFE** or **UNSAFE**

## Sample QR Codes

Test the system with provided samples:

### Safe QR Codes (in `sample_qr_codes/safe/`)
- whatsapp.png - WhatsApp link
- google.png - Google search
- phonepe.png - PhonePe payment
- paytm.png - Paytm
- youtube.png - YouTube
- amazon.png - Amazon India

### Unsafe QR Codes (in `sample_qr_codes/unsafe/`)
- url_shortener.png - Bit.ly link
- ip_address.png - IP address URL
- suspicious_tld.png - .tk domain
- phishing.png - URL with @ symbol
- long_url.png - Suspicious long URL

## Trusted Domains

The system automatically marks these as SAFE:
- Payment: PhonePe, Paytm, Google Pay
- Social: WhatsApp, Facebook, Instagram, Twitter
- E-commerce: Amazon, Flipkart
- Tech: Google, Microsoft, Apple
- Government: .gov.in, .nic.in

## Detection Methods

1. **Whitelist Check** - Instant recognition of trusted domains
2. **URLhaus API** - Real-time malware database (free, no key required)
3. **Pattern Analysis** - Detects URL shorteners, IP addresses, suspicious TLDs
4. **Structure Analysis** - Checks URL length and subdomain count

## Project Structure

```
QR_detection/
├── users/
│   └── views.py              # Main detection logic
├── sample_qr_codes/
│   ├── safe/                 # Safe QR code samples
│   └── unsafe/               # Unsafe QR code samples
├── requirements.txt          # Dependencies
├── generate_samples.py       # Generate sample QR codes
└── README.md                 # This file
```

## Dependencies

- Django 5.2.1
- opencv-python 4.11.0.86
- requests 2.32.3
- Pillow 11.2.1
- qrcode 8.0

## Testing

Upload any QR code image from:
- `sample_qr_codes/safe/` - Should show **SAFE**
- `sample_qr_codes/unsafe/` - Should show **UNSAFE**
- Your own QR codes - Works with any QR code image

## Regenerate Sample QR Codes

```bash
python generate_samples.py
```

## Free API Used

- **URLhaus API** (abuse.ch)
  - No API key required
  - Unlimited requests
  - Real-time malware database

## Troubleshooting

**QR code not detected?**
- Use clear, high-resolution image
- Ensure QR code is not damaged

**Module not found?**
```bash
pip install -r requirements.txt
```

**Port already in use?**
```bash
python manage.py runserver 8080
```

## Output Examples

### SAFE Result
```
✓ SAFE
https://wa.me/1234567890
This QR code is from a trusted source.
```

### UNSAFE Result
```
✗ UNSAFE
http://bit.ly/malicious123
This QR code may be dangerous. Do not scan!
```

## License

Educational and security research purposes.

## Last Updated

2026-03-24

