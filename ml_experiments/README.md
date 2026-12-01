# 🧪 Machine Learning Lab Experiments (2–10)

Simple, self-contained Python implementations for Experiments 2 through 10.

| Exp | Topic | Script | Output / Plot |
| :-: | :--- | :--- | :--- |
| **2** | Data Preprocessing (Imputation, Standardization, Normalization, One-Hot, No Leakage) | [`exp02_preprocessing.py`](exp02_preprocessing.py) | Console tables |
| **3** | k-Nearest Neighbours on Iris (Euclidean/Manhattan, Scaling, Bias-Variance) | [`exp03_knn_iris.py`](exp03_knn_iris.py) | Correct vs. Wrong predictions |
| **4** | SVM (Linear & RBF) + 2D Decision Boundary Meshgrid | [`exp04_svm_visualization.py`](exp04_svm_visualization.py) | `outputs/exp04_svm_boundaries.png` |
| **5** | Naïve Bayes on CSV (GaussianNB & CategoricalNB with Laplace Smoothing) | [`exp05_naive_bayes_csv.py`](exp05_naive_bayes_csv.py) | `data/weather_play.csv` + accuracy |
| **6** | Decision Tree (ID3 from scratch: Entropy & Information Gain on Play Tennis) | [`exp06_decision_tree_id3.py`](exp06_decision_tree_id3.py) | Learned tree & query predictions |
| **7** | Linear Regression (OLS, $R^2$, RMSE, Residual Plot) | [`exp07_linear_regression.py`](exp07_linear_regression.py) | `outputs/exp07_linear_regression.png` |
| **8** | Logistic Regression (Sigmoid, Log-Loss, Probability Curve) | [`exp08_logistic_regression.py`](exp08_logistic_regression.py) | `outputs/exp08_logistic_regression.png` |
| **9** | K-Means Clustering (WCSS / Inertia, Elbow Method, K-Means++) | [`exp09_kmeans_elbow_clusters.py`](exp09_kmeans_clustering.py) | `outputs/exp09_kmeans_elbow_clusters.png` |
| **10** | ANN + Backpropagation from scratch in NumPy (XOR) | [`exp10_ann_backprop_numpy.py`](exp10_ann_backprop_numpy.py) | Training loss & XOR predictions |

## Run Any Experiment
```bash
cd airspace-radar
venv/bin/python3 ml_experiments/exp02_preprocessing.py
```

