"""
Batch test the QR code detection system with sample images
This script simulates what the web application does
"""
import os
import cv2
import joblib
import numpy as np

def detect_qr_code(image):
    """Try multiple methods to detect and decode QR code"""
    detector = cv2.QRCodeDetector()

    # Method 1: Standard detection
    data, bbox, _ = detector.detectAndDecode(image)
    if data:
        return data.strip()

    # Method 2: Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    data, bbox, _ = detector.detectAndDecode(gray)
    if data:
        return data.strip()

    # Method 3: Contrast enhancement
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    enhanced = clahe.apply(gray)
    data, bbox, _ = detector.detectAndDecode(enhanced)
    if data:
        return data.strip()

    # Method 4: Thresholding
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    data, bbox, _ = detector.detectAndDecode(thresh)
    if data:
        return data.strip()

    return None

def test_prediction():
    """Test the complete prediction pipeline"""
    print("\n" + "="*70)
    print("QR Code Malicious URL Detection - Batch Test")
    print("="*70)

    # Load model
    model_path = 'saved_models/url_classifier_rf.pkl'
    if not os.path.exists(model_path):
        print("\n[ERROR] Model not found. Please train the model first.")
        print("        Go to the web application and click 'Training'")
        return

    print("\n[1] Loading trained model...")
    model, vectorizer, label_encoder = joblib.load(model_path)
    print("    Model loaded successfully!")

    # Test categories
    categories = ['benign', 'phishing', 'malware', 'defacement']
    results = {cat: {'correct': 0, 'total': 0, 'failed': 0} for cat in categories}

    print("\n[2] Testing QR code detection and classification...")
    print("-"*70)

    for category in categories:
        category_dir = os.path.join('examples', category)
        if not os.path.exists(category_dir):
            continue

        print(f"\n{category.upper()} Category:")

        for filename in sorted(os.listdir(category_dir)):
            if not filename.endswith('.png'):
                continue

            filepath = os.path.join(category_dir, filename)
            results[category]['total'] += 1

            # Read and detect QR code
            image = cv2.imread(filepath)
            if image is None:
                print(f"  {filename}: [FAILED] Could not read image")
                results[category]['failed'] += 1
                continue

            qr_data = detect_qr_code(image)
            if not qr_data:
                print(f"  {filename}: [FAILED] No QR code detected")
                results[category]['failed'] += 1
                continue

            # Predict
            input_vector = vectorizer.transform([qr_data])
            pred = model.predict(input_vector)[0]
            predicted_label = label_encoder.inverse_transform([pred])[0]
            pred_proba = model.predict_proba(input_vector)[0]
            confidence = max(pred_proba) * 100

            # Check if correct
            is_correct = predicted_label.lower() == category.lower()
            if is_correct:
                results[category]['correct'] += 1
                status = "[OK]"
            else:
                status = "[WRONG]"

            print(f"  {filename}: {status} Predicted: {predicted_label} ({confidence:.1f}%)")

    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)

    total_correct = 0
    total_tests = 0
    total_failed = 0

    for category in categories:
        correct = results[category]['correct']
        total = results[category]['total']
        failed = results[category]['failed']

        total_correct += correct
        total_tests += total
        total_failed += failed

        if total > 0:
            accuracy = (correct / total) * 100
            print(f"\n{category.capitalize()}:")
            print(f"  Correct: {correct}/{total} ({accuracy:.1f}%)")
            if failed > 0:
                print(f"  Failed to detect: {failed}")

    print("\n" + "-"*70)
    overall_accuracy = (total_correct / total_tests) * 100 if total_tests > 0 else 0
    print(f"Overall Accuracy: {total_correct}/{total_tests} ({overall_accuracy:.1f}%)")
    if total_failed > 0:
        print(f"Detection Failures: {total_failed}")
    print("="*70)

    # Recommendations
    if overall_accuracy < 70:
        print("\n[!] Low accuracy detected. Consider:")
        print("    - Retraining the model with more data")
        print("    - Checking if the dataset is balanced")
        print("    - Adjusting model parameters")
    elif overall_accuracy >= 90:
        print("\n[SUCCESS] Excellent accuracy! The system is working well.")
    else:
        print("\n[OK] Good accuracy. The system is functional.")

if __name__ == "__main__":
    test_prediction()
