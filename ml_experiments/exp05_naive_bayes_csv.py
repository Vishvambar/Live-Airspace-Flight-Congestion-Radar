"""
Experiment 5: Naive Bayes Classifier (.CSV)
Covers:
  - Bayes' Theorem with conditional independence: P(y|X) ~ P(y) * prod P(x_i|y)
  - Loading a CSV file, splitting train/test, fitting GaussianNB
  - Zero-frequency problem (Laplace smoothing) & log-probabilities against underflow
"""

from pathlib import Path
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import CategoricalNB, GaussianNB
from sklearn.preprocessing import OrdinalEncoder

DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
CSV_PATH = DATA_DIR / "weather_play.csv"

# 1. Create a clean sample CSV dataset if not present
sample_csv = pd.DataFrame({
    "outlook":  ["Sunny", "Sunny", "Overcast", "Rain", "Rain", "Rain", "Overcast", "Sunny", "Sunny", "Rain", "Sunny", "Overcast", "Overcast", "Rain"],
    "temp":     [85, 80, 83, 70, 68, 65, 64, 72, 69, 75, 75, 72, 81, 71],
    "humidity": [85, 90, 78, 96, 80, 70, 65, 95, 70, 80, 70, 90, 75, 80],
    "windy":    [0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1],
    "play":     [0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0],
})
sample_csv.to_csv(CSV_PATH, index=False)

# 2. Load CSV
df = pd.read_csv(CSV_PATH)
print(f"Loaded CSV ({len(df)} rows) from {CSV_PATH.name}")

# Encode categorical 'outlook' column
encoder = OrdinalEncoder()
df["outlook_enc"] = encoder.fit_transform(df[["outlook"]])

X = df[["outlook_enc", "temp", "humidity", "windy"]]
y = df["play"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.28, random_state=42, stratify=y
)

# 3. Gaussian Naive Bayes (uses log-probabilities internally to prevent underflow)
gnb = GaussianNB()
gnb.fit(X_train, y_train)
y_pred = gnb.predict(X_test)

print(f"\nGaussianNB Test Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# 4. Categorical Naive Bayes with Laplace Smoothing (alpha=1.0 fixes zero-frequency)
cnb = CategoricalNB(alpha=1.0)
cnb.fit(X_train[["outlook_enc", "windy"]], y_train)
cnb_acc = accuracy_score(y_test, cnb.predict(X_test[["outlook_enc", "windy"]]))
print(f"CategoricalNB (Laplace alpha=1.0) Test Accuracy: {cnb_acc * 100:.2f}%")

