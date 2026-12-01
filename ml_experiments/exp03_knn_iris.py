"""
Experiment 3: k-Nearest Neighbours (Iris Dataset)
Covers:
  - Euclidean vs. Manhattan distance (non-parametric lazy learning)
  - KNeighborsClassifier with StandardScaler
  - Printing correct vs. wrong predictions
  - Effect of feature scaling & Bias-Variance trade-off (k -> 1 vs. k -> N)
"""

import numpy as np
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

# 1. Load Iris dataset
iris = load_iris()
X, y = iris.data, iris.target
target_names = iris.target_names

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# 2. Scale features (k-NN relies on distance; unscaled large features dominate!)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 3. Train k-NN (k=5, Euclidean distance p=2)
knn = KNeighborsClassifier(n_neighbors=5, metric="minkowski", p=2)
knn.fit(X_train_scaled, y_train)
y_pred = knn.predict(X_test_scaled)

print(f"k-NN Accuracy (k=5, Euclidean, Scaled): {accuracy_score(y_test, y_pred) * 100:.2f}%\n")

# 4. Print Correct vs. Wrong predictions
print("=== Predictions Sample (Correct vs. Wrong) ===")
wrong_count = 0
for i in range(len(y_test)):
    actual = target_names[y_test[i]]
    pred = target_names[y_pred[i]]
    status = "CORRECT" if y_test[i] == y_pred[i] else "WRONG  "
    if status.startswith("WRONG"):
        wrong_count += 1
    if i < 12 or status.startswith("WRONG"):
        print(f"Sample {i:2d} | Actual: {actual:<10s} | Predicted: {pred:<10s} | {status}")
print(f"\nTotal Correct: {len(y_test) - wrong_count}/{len(y_test)} | Total Wrong: {wrong_count}")

# 5. Compare Euclidean (p=2) vs Manhattan (p=1) and Bias-Variance across k
print("\n=== Bias-Variance Trade-off across k ===")
for k in [1, 3, 5, 15, 40]:
    for metric_name, p_val in [("Euclidean", 2), ("Manhattan", 1)]:
        clf = KNeighborsClassifier(n_neighbors=k, p=p_val)
        clf.fit(X_train_scaled, y_train)
        acc = accuracy_score(y_test, clf.predict(X_test_scaled))
        print(f"k={k:2d} ({metric_name:<9s}) -> Test Accuracy: {acc * 100:.2f}%")

