"""
Experiment 9: K-Means Clustering + Elbow Method
Covers:
  - Minimizing Within-Cluster Sum of Squares (WCSS / Inertia)
  - Lloyd's EM-style loop with K-Means++ initialization
  - Elbow method plot & cluster/centroid visualization saved to outputs/exp09_kmeans_elbow_clusters.png
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs

OUT_DIR = Path(__file__).resolve().parent / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Generate 4 spherical clusters
X, _ = make_blobs(n_samples=240, centers=4, cluster_std=0.85, random_state=42)

# 2. Elbow Method: compute WCSS (inertia) for k = 1..7
k_values = list(range(1, 8))
inertias = []
for k in k_values:
    km = KMeans(n_clusters=k, init="k-means++", n_init=10, random_state=42)
    km.fit(X)
    inertias.append(km.inertia_)
    print(f"k={k} -> WCSS (Inertia): {km.inertia_:.2f}")

# 3. Fit final K-Means with k=4
kmeans_final = KMeans(n_clusters=4, init="k-means++", n_init=10, random_state=42)
labels = kmeans_final.fit_predict(X)
centroids = kmeans_final.cluster_centers_

# 4. Plot Elbow Curve + Clusters & Centroids
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

axes[0].plot(k_values, inertias, marker="o", color="#2563eb", linewidth=2)
axes[0].axvline(4, color="#dc2626", linestyle="--", label="Elbow at k=4")
axes[0].set_title("Elbow Method (WCSS vs. k)")
axes[0].set_xlabel("Number of Clusters (k)")
axes[0].set_ylabel("WCSS / Inertia")
axes[0].legend()

axes[1].scatter(X[:, 0], X[:, 1], c=labels, cmap="viridis", s=35, alpha=0.8)
axes[1].scatter(centroids[:, 0], centroids[:, 1], c="red", marker="X", s=200, edgecolors="k", label="Centroids")
axes[1].set_title("K-Means Clustering (k=4, K-Means++)")
axes[1].set_xlabel("Feature 1")
axes[1].set_ylabel("Feature 2")
axes[1].legend()

plt.tight_layout()
out_path = OUT_DIR / "exp09_kmeans_elbow_clusters.png"
plt.savefig(out_path, dpi=150)
print(f"Saved plot to {out_path}")

