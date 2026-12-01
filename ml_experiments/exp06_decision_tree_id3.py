"""
Experiment 6: Decision Tree (ID3 Algorithm from Scratch)
Covers:
  - Shannon Entropy: H(S) = -sum(p_i * log2(p_i))
  - Information Gain: IG(S, A) = H(S) - sum((|S_v| / |S|) * H(S_v))
  - Building an ID3 tree on Play Tennis categorical data & classifying new queries
  - Note: ID3 favors high-cardinality attributes (fixed by Gain Ratio in C4.5)
"""

import math
from collections import Counter
import pandas as pd

# 1. Classic Play Tennis Categorical Dataset
df = pd.DataFrame({
    "Outlook":     ["Sunny", "Sunny", "Overcast", "Rain", "Rain", "Rain", "Overcast", "Sunny", "Sunny", "Rain", "Sunny", "Overcast", "Overcast", "Rain"],
    "Temperature": ["Hot", "Hot", "Hot", "Mild", "Cool", "Cool", "Cool", "Mild", "Cool", "Mild", "Mild", "Mild", "Hot", "Mild"],
    "Humidity":    ["High", "High", "High", "High", "Normal", "Normal", "Normal", "High", "Normal", "Normal", "Normal", "High", "Normal", "High"],
    "Wind":        ["Weak", "Strong", "Weak", "Weak", "Weak", "Strong", "Strong", "Weak", "Weak", "Weak", "Strong", "Strong", "Weak", "Strong"],
    "Play":        ["No", "No", "Yes", "Yes", "Yes", "No", "Yes", "No", "Yes", "Yes", "Yes", "Yes", "Yes", "No"],
})


def entropy(labels) -> float:
    """Compute Shannon Entropy H(S) in bits."""
    total = len(labels)
    counts = Counter(labels)
    return -sum((c / total) * math.log2(c / total) for c in counts.values() if c > 0)


def information_gain(data: pd.DataFrame, attr: str, target: str = "Play") -> float:
    """Compute Information Gain IG(S, A)."""
    base_h = entropy(data[target])
    total = len(data)
    weighted_h = 0.0
    for val, subset in data.groupby(attr):
        weighted_h += (len(subset) / total) * entropy(subset[target])
    return base_h - weighted_h


def build_id3(data: pd.DataFrame, features: list, target: str = "Play"):
    """Recursively build an ID3 decision tree."""
    labels = data[target].tolist()
    if len(set(labels)) == 1:
        return labels[0]
    if not features:
        return Counter(labels).most_common(1)[0][0]

    gains = {f: information_gain(data, f, target) for f in features}
    best_attr = max(gains, key=gains.get)
    tree = {best_attr: {}}

    remaining = [f for f in features if f != best_attr]
    majority = Counter(labels).most_common(1)[0][0]

    for val, subset in data.groupby(best_attr):
        tree[best_attr][val] = build_id3(subset, remaining, target) if len(subset) > 0 else majority
    tree[best_attr]["_default"] = majority
    return tree


def predict(tree, sample: dict):
    """Traverse the ID3 tree to classify a new sample."""
    if not isinstance(tree, dict):
        return tree
    root_attr = next(iter(tree))
    val = sample.get(root_attr)
    subtree = tree[root_attr].get(val, tree[root_attr]["_default"])
    return predict(subtree, sample)


# 2. Display Root Entropy & Information Gains
print(f"Root Entropy H(S): {entropy(df['Play']):.4f} bits")
features = ["Outlook", "Temperature", "Humidity", "Wind"]
for f in features:
    print(f"  IG(S, {f:<11s}) = {information_gain(df, f):.4f}")

# 3. Build Tree & Classify New Queries
id3_tree = build_id3(df, features)
print("\nLearned ID3 Tree:")
print(id3_tree)

queries = [
    {"Outlook": "Sunny", "Temperature": "Cool", "Humidity": "High", "Wind": "Strong"},
    {"Outlook": "Overcast", "Temperature": "Hot", "Humidity": "High", "Wind": "Weak"},
    {"Outlook": "Rain", "Temperature": "Mild", "Humidity": "Normal", "Wind": "Weak"},
]
print("\n=== New Query Predictions ===")
for q in queries:
    print(f"Query: {q} -> Play: {predict(id3_tree, q)}")

