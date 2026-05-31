# main.py — Spam Email Detector
# Run this file to execute the full project

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay
import os

# ── Setup ─────────────────────────────────────
os.makedirs('outputs/charts', exist_ok=True)

# ── Load ──────────────────────────────────────
df = pd.read_csv('data/emails.csv')

# ── Clean ─────────────────────────────────────
df['Message'] = df['Message'].str.lower()
df['Message'] = df['Message'].str.replace(r'[^\w\s]', '', regex=True)
df['Message'] = df['Message'].str.strip()

# ── Vectorise ─────────────────────────────────
vectorizer = TfidfVectorizer(stop_words='english', max_features=3000)
X = vectorizer.fit_transform(df['Message'])
y = df['Label'].map({'spam': 1, 'ham': 0})

# ── Split and Train ───────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
model = MultinomialNB()
model.fit(X_train, y_train)

# ── Evaluate ──────────────────────────────────
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")
print(classification_report(y_test, y_pred, target_names=['Ham', 'Spam']))

# ── Confusion Matrix ──────────────────────────
ConfusionMatrixDisplay.from_estimator(
    model, X_test, y_test,
    display_labels=['Ham', 'Spam'], cmap='Blues')
plt.title('Spam Detector — Confusion Matrix')
plt.tight_layout()
plt.savefig('outputs/charts/confusion_matrix.png')
plt.close()

# ── Predict New Emails ────────────────────────
def predict_email(message):
    message = message.lower().replace(r'[^\w\s]', '')
    vec = vectorizer.transform([message])
    pred = model.predict(vec)[0]
    return "🚨 SPAM" if pred == 1 else "✅ NOT SPAM"

test_emails = [
    "Win a free iPhone click now",
    "Hey are we meeting at 5",
    "Urgent your account is at risk",
    "Please send me the notes"
]

print("\nLive Email Test:")
print("-" * 40)
for email in test_emails:
    print(f"{predict_email(email)} → {email}")

print("\n✅ Spam Detector complete. Check outputs/charts/ folder.")