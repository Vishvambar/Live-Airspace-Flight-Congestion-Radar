"""
Experiment 8: Logistic Regression (Sigmoid + Log-Loss)
Covers:
  - Sigmoid function: sigma(z) = 1 / (1 + exp(-z))
  - Binary Cross-Entropy (Log-Loss) optimization
  - Binary classification + probability curve plot saved to outputs/exp08_logistic_regression.png
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss
from sklearn.model_selection import train_test_split

OUT_DIR = Path(__file__).resolve().parent / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Study hours vs. Pass (1) / Fail (0)
rng = np.random.default_rng(7)
hours = np.concatenate([rng.normal(2.5, 0.9, 40), rng.normal(6.2, 1.0, 40)]).reshape(-1, 1)
passed = np.array([0] * 40 + [1] * 40)

X_train, X_test, y_train, y_test = train_test_split(
    hours, passed, test_size=0.25, random_state=42, stratify=passed
)

# 2. Train Logistic Regression
clf = LogisticRegression()
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)
y_prob = clf.predict_proba(X_test)[:, 1]

print(f"Test Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")
print(f"Binary Cross-Entropy (Log-Loss): {log_loss(y_test, y_prob):.4f}")

# 3. Plot Sigmoid Probability Curve & Decision Threshold (0.5)
x_grid = np.linspace(hours.min() - 0.5, hours.max() + 0.5, 200).reshape(-1, 1)
p_grid = clf.predict_proba(x_grid)[:, 1]
boundary_x = -clf.intercept_[0] / clf.coef_[0][0]

plt.figure(figsize=(8, 4.8))
plt.scatter(X_train, y_train, c=y_train, cmap="bwr", edgecolors="k", alpha=0.8, label="Train Samples")
plt.plot(x_grid, p_grid, color="#111827", linewidth=2.5, label="Sigmoid P(y=1|x)")
plt.axhline(0.5, color="#6b7280", linestyle="--", label="Threshold = 0.5")
plt.axvline(boundary_x, color="#16a34a", linestyle=":", linewidth=2, label=f"Decision Boundary ({boundary_x:.2f} hrs)")
plt.title("Logistic Regression: Sigmoid Probability Curve")
plt.xlabel("Study Hours")
plt.ylabel("Probability of Passing")
plt.legend()
plt.tight_layout()

out_path = OUT_DIR / "exp08_logistic_regression.png"
plt.savefig(out_path, dpi=150)
print(f"Decision boundary at {boundary_x:.2f} hours | Saved plot to {out_path}")

