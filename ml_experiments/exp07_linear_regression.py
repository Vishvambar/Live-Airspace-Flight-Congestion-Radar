"""
Experiment 7: Linear Regression (OLS) + Residual Analysis
Covers:
  - Ordinary Least Squares minimizing MSE = (1/n) * sum((y - y_hat)^2)
  - Evaluating R^2 and RMSE
  - Plotting fitted regression line and residuals to outputs/exp07_linear_regression.png
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

OUT_DIR = Path(__file__).resolve().parent / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Synthetic house-size (sq ft) vs. price (lakhs INR) dataset
rng = np.random.default_rng(42)
X = rng.uniform(600, 2500, size=(80, 1))
y = 12.0 + 0.045 * X.squeeze() + rng.normal(0, 6.0, size=80)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# 2. Fit OLS Linear Regression
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print(f"Slope (w): {model.coef_[0]:.4f} | Intercept (b): {model.intercept_:.4f}")
print(f"Test RMSE: {rmse:.3f} | Test R^2: {r2:.4f}")

# 3. Plot Regression Fit & Residuals
residuals = y_test - y_pred
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

axes[0].scatter(X_test, y_test, color="#2563eb", label="Actual", alpha=0.8)
x_line = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)
axes[0].plot(x_line, model.predict(x_line), color="#dc2626", linewidth=2, label="OLS Fit")
axes[0].set_title(f"Linear Regression Fit (R² = {r2:.3f})")
axes[0].set_xlabel("Area (sq ft)")
axes[0].set_ylabel("Price (Lakhs)")
axes[0].legend()

axes[1].scatter(y_pred, residuals, color="#059669", alpha=0.8)
axes[1].axhline(0, color="#111827", linestyle="--", linewidth=1.5)
axes[1].set_title(f"Residuals Plot (RMSE = {rmse:.2f})")
axes[1].set_xlabel("Predicted Price")
axes[1].set_ylabel("Residual (y - y_hat)")

plt.tight_layout()
out_path = OUT_DIR / "exp07_linear_regression.png"
plt.savefig(out_path, dpi=150)
print(f"Saved plot to {out_path}")

