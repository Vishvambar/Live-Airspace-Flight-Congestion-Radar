# 📚 Machine Learning Experiments (2–10): Detailed Theory & Study Guide

A complete theoretical and practical guide for **Experiments 2 through 10** in [`ml_experiments/`](README.md).

---

## Experiment 2: Data Preprocessing (`exp02_preprocessing.py`)

### 1. Theory & Core Concepts
Real-world datasets contain missing values (`NaN`), mixed numerical scales (e.g., age `25–51` vs. income `35,000–88,000`), and categorical text (`"Pune"`, `"Mumbai"`). Machine learning algorithms require clean, numerical, similarly scaled inputs.

1. **Imputation (`SimpleImputer`):** Replaces missing values with a statistic computed from the training set (mean, median for skewed numeric data, or most-frequent/mode for categories).
2. **Standardization (`StandardScaler`):** Centers features to zero mean and unit variance:
   $$z = \frac{x - \mu}{\sigma}$$
   Useful when features follow roughly Gaussian distributions or when using distance/gradient-based models (k-NN, SVM, Logistic/Linear Regression, ANN).
3. **Normalization (`MinMaxScaler`):** Rescales features into a fixed range $[0, 1]$:
   $$x_{\text{norm}} = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$$
4. **Encoding (`OneHotEncoder`):** Converts nominal categories (e.g., `city`) into binary indicator columns (`city_Delhi`, `city_Pune`) so models do not assume a false numeric order.

### 2. Crucial Viva Concept: Data Leakage
- **What it is:** Fitting `SimpleImputer` or `StandardScaler` on the **entire** dataset before `train_test_split` leaks test-set mean/variance/median into training.
- **How we prevent it:** Always call `train_test_split` **first**, then `preprocessor.fit_transform(X_train)` and `preprocessor.transform(X_test)`.

---

## Experiment 3: k-Nearest Neighbours on Iris (`exp03_knn_iris.py`)

### 1. Theory & Core Concepts
**k-NN** is a **non-parametric, lazy-learning** algorithm: it stores the training data during `fit()` and defers computation until `predict()`, classifying a query point by majority vote of its $k$ closest neighbors.

- **Distance Metrics (Minkowski family):**
  - **Euclidean ($p=2$):** $d(x, y) = \sqrt{\sum_{i=1}^d (x_i - y_i)^2}$
  - **Manhattan ($p=1$):** $d(x, y) = \sum_{i=1}^d |x_i - y_i|$

### 2. Crucial Viva Concepts
- **Why k-NN breaks without feature scaling:** Large-scale features (e.g., income in thousands) dominate Euclidean distance over small-scale features (e.g., petal width in cm). `StandardScaler` puts all features on equal footing.
- **Bias-Variance Trade-off:**
  - **$k \to 1$:** Low bias, **high variance** (overfits noise; jagged decision boundary).
  - **$k \to N$:** Low variance, **high bias** (underfits; predicts global majority class).

---

## Experiment 4: Support Vector Machine + Visualization (`exp04_svm_visualization.py`)

### 1. Theory & Core Concepts
An **SVM** finds the **maximum-margin hyperplane** that separates classes with the widest possible gap between the closest points (**support vectors**).

- **Hard-Margin Objective:** $\min_{w, b} \frac{1}{2} \|w\|^2$ subject to $y_i(w \cdot x_i + b) \ge 1$.
- **Soft-Margin & Hinge Loss:** Real data overlaps, so slack variables $\xi_i$ and regularization $C$ are introduced:
  $$\min_{w, b} \frac{1}{2}\|w\|^2 + C \sum_{i=1}^n \max(0, 1 - y_i(w \cdot x_i + b))$$
- **Kernel Trick:** Maps non-linearly separable data into a higher-dimensional space implicitly via $K(x_i, x_j) = \phi(x_i)\cdot\phi(x_j)$.
  - **Linear Kernel:** $K(x_i, x_j) = x_i \cdot x_j$
  - **RBF (Gaussian) Kernel:** $K(x_i, x_j) = \exp(-\gamma \|x_i - x_j\|^2)$

### 2. Crucial Viva Concepts
- **$C$ parameter:** Large $C$ penalizes misclassifications heavily (narrow margin, risk of overfitting); small $C$ allows a wider margin (smoother, more tolerant).
- **$\gamma$ (gamma) in RBF:** Large $\gamma$ gives each point a very tight radius of influence (complex, wiggly islands → overfitting); small $\gamma$ creates broad, smooth boundaries.

---

## Experiment 5: Naïve Bayes on CSV (`exp05_naive_bayes_csv.py`)

### 1. Theory & Core Concepts
Naïve Bayes applies **Bayes' Theorem** with the **"naïve" conditional independence assumption** that all features $x_1, \dots, x_d$ are independent given the class $y$:
$$P(y \mid X) \propto P(y) \prod_{i=1}^d P(x_i \mid y)$$

- **GaussianNB:** Assumes continuous features follow a Normal distribution $\mathcal{N}(\mu_y, \sigma_y^2)$ per class.
- **CategoricalNB:** Computes discrete frequency probabilities $P(x_i = v \mid y)$ for categorical features.

### 2. Crucial Viva Concepts
- **Zero-Frequency Problem & Laplace Smoothing:** If a category value never appeared with class $y$ in training, $P(x_i \mid y) = 0$ wipes out the entire product. Adding $\alpha = 1$ (Laplace smoothing) ensures non-zero probabilities:
  $$P(x_i \mid y) = \frac{\text{count}(x_i, y) + \alpha}{N_y + \alpha \cdot K}$$
- **Log-Probabilities:** Multiplying many small probabilities causes floating-point **underflow** toward `0.0`. Taking logs turns products into sums: $\log P(y) + \sum \log P(x_i \mid y)$.

---

## Experiment 6: Decision Tree — ID3 (`exp06_decision_tree_id3.py`)

### 1. Theory & Core Concepts
**ID3** (Iterative Dichotomiser 3) builds a classification tree top-down by greedily picking the attribute that maximizes **Information Gain** (reduction in impurity).

- **Shannon Entropy:** Measures disorder/uncertainty in a dataset $S$:
  $$H(S) = -\sum_{i=1}^c p_i \log_2 p_i$$
  ($H = 0$ when pure; $H = 1$ for a 50/50 binary split.)
- **Information Gain:**
  $$IG(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)$$

### 2. Crucial Viva Concepts
- **High-Cardinality Bias:** ID3 favors attributes with many unique values (like an `ID` column) because each split produces tiny, pure subsets with high $IG$. **C4.5** fixes this using **Gain Ratio** ($IG / \text{SplitInfo}$).
- **Continuous Features:** Vanilla ID3 only handles categorical attributes; continuous values require threshold discretization (used in C4.5 / CART).

---

## Experiment 7: Linear Regression (`exp07_linear_regression.py`)

### 1. Theory & Core Concepts
Linear Regression models a continuous target $\hat{y} = w^T x + b$ by minimizing **Mean Squared Error (MSE)**:
$$\text{MSE} = \frac{1}{n} \sum_{i=1}^n (y_i - \hat{y}_i)^2$$

- **Ordinary Least Squares (OLS) Closed-Form:** $\hat{w} = (X^T X)^{-1} X^T y$.
- **Evaluation Metrics:**
  - **RMSE:** $\sqrt{\text{MSE}}$ (error in the same units as $y$).
  - **$R^2$ (Coefficient of Determination):** $1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ (proportion of variance explained; `1.0` = perfect).
- **Residual Plot:** Plots $y_i - \hat{y}_i$ vs. $\hat{y}_i$; random scatter around `0` confirms linearity and constant variance (homoscedasticity).

### 2. Crucial Viva Concept
- **When OLS closed-form $(X^T X)^{-1} X^T y$ fails:**
  1. **Multicollinearity / $p > n$:** $X^T X$ is singular (non-invertible).
  2. **Huge feature count $d$:** Matrix inversion costs $O(d^3)$—use **Gradient Descent** or Ridge ($L_2$) regularization instead.

---

## Experiment 8: Logistic Regression (`exp08_logistic_regression.py`)

### 1. Theory & Core Concepts
Despite its name, Logistic Regression is a **binary classification** algorithm that passes a linear score $z = w^T x + b$ through the **Sigmoid** function to output a probability $\hat{p} \in (0, 1)$:
$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

- **Loss Function — Binary Cross-Entropy (Log-Loss):**
  $$L = -\frac{1}{n} \sum_{i=1}^n \left[ y_i \log(\hat{p}_i) + (1 - y_i)\log(1 - \hat{p}_i) \right]$$
- **Decision Boundary:** Where $\sigma(z) = 0.5 \iff w^T x + b = 0$.

### 2. Crucial Viva Concept
- **Why MSE is NOT used for Logistic Regression:** Passing the non-linear Sigmoid into MSE produces a **non-convex** loss surface with flat plateaus and local minima, trapping Gradient Descent. Log-Loss is **convex** with respect to $(w, b)$, guaranteeing a single global minimum.

---

## Experiment 9: K-Means Clustering (`exp09_kmeans_clustering.py`)

### 1. Theory & Core Concepts
**K-Means** is an **unsupervised** partitioning algorithm that groups unlabeled points into $k$ clusters by minimizing **Within-Cluster Sum of Squares (WCSS / Inertia)**:
$$\text{WCSS} = \sum_{j=1}^k \sum_{x_i \in C_j} \|x_i - \mu_j\|^2$$

- **Lloyd's EM-Style Algorithm:**
  1. Initialize $k$ centroids.
  2. **E-step (Assign):** Assign each point to its nearest centroid.
  3. **M-step (Update):** Recompute each centroid $\mu_j$ as the mean of its assigned points.
  4. Repeat until centroids stop moving.
- **Elbow Method:** Plot WCSS vs. $k$; the "elbow" point where marginal WCSS reduction sharply flattens indicates the optimal $k$.

### 2. Crucial Viva Concepts
- **Sensitivity to Initialization:** Random initial centroids can converge to poor local minima. **K-Means++** spreads initial centroids apart probabilistically.
- **Failure Cases:** Assumes spherical, equal-variance clusters; struggles with crescent/ring shapes (use **DBSCAN**) or heavy outliers.

---

## Experiment 10: ANN & Backpropagation from Scratch (`exp10_ann_backprop_numpy.py`)

### 1. Theory & Core Concepts
A single perceptron cannot solve **XOR** because XOR is **not linearly separable**. Adding a hidden layer with non-linear activations (**Sigmoid**) allows a 2-layer Multi-Layer Perceptron (MLP) to learn non-linear boundaries.

- **Forward Pass:**
  $$Z_1 = X W_1 + b_1, \quad A_1 = \sigma(Z_1), \quad Z_2 = A_1 W_2 + b_2, \quad \hat{y} = \sigma(Z_2)$$
- **Backward Pass (Chain Rule):** Computes gradients from output back to input:
  $$\frac{\partial L}{\partial W_2} = A_1^T \left( \frac{\partial L}{\partial \hat{y}} \odot \sigma'(Z_2) \right), \quad \frac{\partial L}{\partial W_1} = X^T \left( (\delta_2 W_2^T) \odot \sigma'(Z_1) \right)$$
  where $\sigma'(z) = \sigma(z)(1 - \sigma(z))$.
- **Gradient Descent Update:** $W \leftarrow W - \eta \frac{\partial L}{\partial W}$.

### 2. Crucial Viva Concepts
- **Symmetry Breaking:** Initializing all weights to `0` causes every hidden neuron to compute identical activations and gradients, so they never specialize. Random initialization breaks symmetry.
- **Vanishing Gradients with Sigmoid:** Since $\max \sigma'(z) = 0.25$ and saturates near `0` for large $|z|$, multiplying derivatives across many layers shrinks gradients exponentially toward `0` (solved in deep nets by **ReLU**).

