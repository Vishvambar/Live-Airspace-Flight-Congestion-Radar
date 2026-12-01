"""
Experiment 2: Data Preprocessing
Covers:
  - Imputation (SimpleImputer)
  - Standardization: z = (x - mean) / std (StandardScaler)
  - Normalization: min-max scaling to [0, 1] (MinMaxScaler)
  - Categorical Encoding (OneHotEncoder)
  - Avoiding Data Leakage: ALWAYS split train/test BEFORE fitting scalers/imputers!
"""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder, StandardScaler

# 1. Create a simple UCI-style dataset with missing values, mixed scales, and categories
data = pd.DataFrame({
    "age": [25, 32, np.nan, 45, 29, 51, np.nan, 38, 41, 27],
    "income": [35000, 52000, 48000, np.nan, 41000, 88000, 62000, 59000, np.nan, 39000],
    "city": ["Pune", "Mumbai", "Delhi", "Pune", np.nan, "Mumbai", "Delhi", "Pune", "Mumbai", "Delhi"],
    "bought": [0, 1, 0, 1, 0, 1, 1, 1, 1, 0],
})

print("=== Raw Dataset ===")
print(data, "\n")

X = data.drop(columns=["bought"])
y = data["bought"]

# 2. Split FIRST to prevent Data Leakage!
# (Fitting imputer/scaler on the full dataset leaks test statistics into training.)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

numeric_cols = ["age", "income"]
categorical_cols = ["city"]

# 3. Build clean preprocessing pipelines
numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),       # z = (x - mu) / sigma
])

categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_pipeline, numeric_cols),
    ("cat", categorical_pipeline, categorical_cols),
])

# 4. Fit ONLY on X_train, then transform both X_train and X_test
X_train_clean = preprocessor.fit_transform(X_train)
X_test_clean = preprocessor.transform(X_test)

feature_names = (
    numeric_cols
    + list(preprocessor.named_transformers_["cat"]["encoder"].get_feature_names_out(categorical_cols))
)

print("=== Preprocessed X_train (Standardized + OneHotEncoded) ===")
print(pd.DataFrame(X_train_clean, columns=feature_names).round(3), "\n")

print("=== Preprocessed X_test (Transformed using Train stats only) ===")
print(pd.DataFrame(X_test_clean, columns=feature_names).round(3), "\n")

# 5. Quick Normalization (Min-Max [0, 1]) demo on numeric training data
imputed_num = SimpleImputer(strategy="median").fit_transform(X_train[numeric_cols])
norm_num = MinMaxScaler().fit_transform(imputed_num)
print("=== Min-Max Normalized X_train Numeric Features [0, 1] ===")
print(pd.DataFrame(norm_num, columns=numeric_cols).round(3))

