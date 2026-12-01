"""
Experiment 4: Support Vector Machine (SVM) + 2D Decision Boundary Visualization
Covers:
  - Maximum-margin hyperplane, Hinge loss, Kernel trick
  - SVC with Linear & RBF kernels
  - 2D meshgrid decision boundary plot saved to outputs/exp04_svm_boundaries.png
  - Role of C (soft margin) and gamma (RBF overfitting control)
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

OUT_DIR = Path(__file__).resolve().parent / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Use first 2 features of Iris (Sepal Length & Width) for 2D visualization
iris = load_iris()
X = iris.data[:, :2]
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# 2. Train Linear and RBF SVMs
models = {
    "Linear Kernel (C=1.0)": SVC(kernel="linear", C=1.0),
    "RBF Kernel (C=1.0, gamma=0.7)": SVC(kernel="rbf", C=1.0, gamma=0.7),
}

# 3. Create 2D meshgrid for decision boundaries
x_min, x_max = X_train_s[:, 0].min() - 0.8, X_train_s[:, 0].max() + 0.8
y_min, y_max = X_train_s[:, 1].min() - 0.8, X_train_s[:, 1].max() + 0.8
xx, yy = np.meshgrid(np.linspace(x_min, x_max, 250), np.linspace(y_min, y_max, 250))

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

for ax, (title, clf) in zip(axes, models.items()):
    clf.fit(X_train_s, y_train)
    acc = accuracy_score(y_test, clf.predict(X_test_s))
    print(f"{title} -> Test Accuracy: {acc * 100:.2f}% | Support Vectors: {len(clf.support_)}")

    Z = clf.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
    ax.contourf(xx, yy, Z, alpha=0.35, cmap=plt.cm.coolwarm)
    ax.scatter(X_train_s[:, 0], X_train_s[:, 1], c=y_train, cmap=plt.cm.coolwarm, edgecolors="k", s=45)
    ax.set_title(f"{title}\nTest Acc: {acc * 100:.1f}%")
    ax.set_xlabel("Sepal Length (standardized)")
    ax.set_ylabel("Sepal Width (standardized)")

plt.tight_layout()
out_path = OUT_DIR / "exp04_svm_boundaries.png"
plt.savefig(out_path, dpi=150)
print(f"Saved plot to {out_path}")

