"""
Quick Start Guide for QR Code Malicious URL Detection System
"""

print("""
================================================================
   QR Code Malicious URL Detection System - Quick Start
================================================================

STEP 1: Check Dataset
""")

import os
import sys

# Check if dataset exists
dataset_path = 'media/malicious_phish.csv'
if os.path.exists(dataset_path):
    print(f"  [OK] Dataset found: {dataset_path}")
    # Get file size
    size_mb = os.path.getsize(dataset_path) / (1024 * 1024)
    print(f"       Size: {size_mb:.2f} MB")
else:
    print(f"  [ERROR] Dataset NOT found: {dataset_path}")
    print("          Please ensure malicious_phish.csv is in the media/ folder")
    sys.exit(1)

print("\nSTEP 2: Check Sample QR Codes")

# Check examples folder
examples_dir = 'examples'
if os.path.exists(examples_dir):
    categories = ['benign', 'phishing', 'malware', 'defacement']
    total_samples = 0
    for cat in categories:
        cat_dir = os.path.join(examples_dir, cat)
        if os.path.exists(cat_dir):
            count = len([f for f in os.listdir(cat_dir) if f.endswith('.png')])
            total_samples += count
            print(f"  [OK] {cat.capitalize()}: {count} samples")
    print(f"\n       Total: {total_samples} sample QR codes available")
else:
    print(f"  [ERROR] Examples folder not found")

print("\nSTEP 3: Check Saved Models")

# Check if model exists
model_path = 'saved_models/url_classifier_rf.pkl'
if os.path.exists(model_path):
    print(f"  [OK] Trained model found: {model_path}")
    size_kb = os.path.getsize(model_path) / 1024
    print(f"       Size: {size_kb:.2f} KB")
    print("       You can skip training and go directly to prediction!")
else:
    print(f"  [WARN] Model NOT found: {model_path}")
    print("         You need to train the model first")

print("\n" + "="*62)
print("NEXT STEPS:")
print("="*62)

if not os.path.exists(model_path):
    print("""
1. Start the Django server:
   python manage.py runserver

2. Open browser and go to:
   http://127.0.0.1:8000

3. Register a new user account

4. Login and go to "Training" page

5. Click "Train Model" and wait for completion

6. Go to "Prediction" page and upload a QR code from examples/
""")
else:
    print("""
1. Start the Django server:
   python manage.py runserver

2. Open browser and go to:
   http://127.0.0.1:8000

3. Login (or register if new user)

4. Go to "Prediction" page

5. Upload a QR code from examples/ folder and test!

Sample QR codes available in:
  - examples/benign/     (safe URLs)
  - examples/phishing/   (phishing URLs)
  - examples/malware/    (malware URLs)
  - examples/defacement/ (defacement URLs)
""")

print("="*62)
print("For more information, see IMPROVEMENTS.md")
print("="*62)
