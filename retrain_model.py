"""
Retrain the model with improved parameters
Run this script to update the model with better accuracy
"""
import os
import sys
import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, precision_score, recall_score, f1_score
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_extraction.text import TfidfVectorizer

print("="*70)
print("Retraining QR Code URL Classifier with Improved Parameters")
print("="*70)

# Load dataset
print("\n[1] Loading dataset...")
df = pd.read_csv('media/malicious_phish.csv')
df.dropna(inplace=True)
print(f"    Loaded {len(df)} URLs")

# Check class distribution
print("\n[2] Class distribution:")
for label, count in df['type'].value_counts().items():
    print(f"    {label}: {count} ({count/len(df)*100:.1f}%)")

X = df['url']
y = df['type']

# Encode labels
print("\n[3] Encoding labels...")
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)
print(f"    Classes: {list(label_encoder.classes_)}")

# Vectorize URLs with improved parameters
print("\n[4] Vectorizing URLs (this may take a minute)...")
vectorizer = TfidfVectorizer(
    max_features=3000,  # More features for better pattern recognition
    ngram_range=(1, 3),  # Character n-grams
    analyzer='char',  # Character-level analysis for URLs
    sublinear_tf=True
)
X_vectorized = vectorizer.fit_transform(X)
print(f"    Feature matrix shape: {X_vectorized.shape}")

# Split data
print("\n[5] Splitting data (80% train, 20% test)...")
X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized, y_encoded,
    test_size=0.2,
    random_state=42,
    stratify=y_encoded
)
print(f"    Training samples: {X_train.shape[0]}")
print(f"    Testing samples: {X_test.shape[0]}")

# Train Random Forest with improved parameters
print("\n[6] Training Random Forest model...")
rf_model = RandomForestClassifier(
    n_estimators=100,  # More trees
    max_depth=20,  # Limit depth
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1,  # Use all CPU cores
    class_weight='balanced',  # Handle class imbalance
    verbose=1
)
rf_model.fit(X_train, y_train)

# Evaluate
print("\n[7] Evaluating model...")
rf_pred = rf_model.predict(X_test)
rf_acc = accuracy_score(y_test, rf_pred)
rf_precision = precision_score(y_test, rf_pred, average='weighted')
rf_recall = recall_score(y_test, rf_pred, average='weighted')
rf_f1 = f1_score(y_test, rf_pred, average='weighted')

print("\n" + "="*70)
print("MODEL PERFORMANCE")
print("="*70)
print(f"Accuracy:  {rf_acc*100:.2f}%")
print(f"Precision: {rf_precision*100:.2f}%")
print(f"Recall:    {rf_recall*100:.2f}%")
print(f"F1-Score:  {rf_f1*100:.2f}%")

print("\nDetailed Classification Report:")
print("-"*70)
print(classification_report(y_test, rf_pred, target_names=label_encoder.classes_))

# Save model
print("\n[8] Saving model...")
os.makedirs('saved_models', exist_ok=True)
model_path = 'saved_models/url_classifier_rf.pkl'
joblib.dump((rf_model, vectorizer, label_encoder), model_path)
print(f"    Model saved to: {model_path}")

# Save model info
info_path = 'saved_models/model_info.txt'
with open(info_path, 'w') as f:
    f.write(f"Model Training Information\n")
    f.write(f"="*50 + "\n")
    f.write(f"Training Date: 2026-03-17\n")
    f.write(f"Total Samples: {len(df)}\n")
    f.write(f"Features: {X_vectorized.shape[1]}\n")
    f.write(f"Classes: {list(label_encoder.classes_)}\n")
    f.write(f"\nPerformance:\n")
    f.write(f"  Accuracy:  {rf_acc*100:.2f}%\n")
    f.write(f"  Precision: {rf_precision*100:.2f}%\n")
    f.write(f"  Recall:    {rf_recall*100:.2f}%\n")
    f.write(f"  F1-Score:  {rf_f1*100:.2f}%\n")
print(f"    Model info saved to: {info_path}")

print("\n" + "="*70)
print("SUCCESS! Model retrained and saved.")
print("You can now use the web application to test predictions.")
print("="*70)
