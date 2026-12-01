"""
Experiment 10: Artificial Neural Network (ANN) + Backpropagation from Scratch (NumPy)
Covers:
  - Pure NumPy 2-layer MLP solving XOR (no Keras/PyTorch)
  - Forward pass with Sigmoid activation
  - Chain-rule Backward pass (gradients dL/dW) & Gradient Descent updates
  - Random weight initialization (why zero-init breaks symmetry)
"""

import numpy as np

# 1. XOR Dataset (non-linearly separable -> requires hidden layer)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)


def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-z))


def sigmoid_deriv(a: np.ndarray) -> np.ndarray:
    return a * (1.0 - a)


# 2. Initialize weights randomly (never all zeros, to break symmetry)
rng = np.random.default_rng(42)
W1 = rng.normal(0, 1, size=(2, 4))
b1 = np.zeros((1, 4))
W2 = rng.normal(0, 1, size=(4, 1))
b2 = np.zeros((1, 1))

lr = 0.5
epochs = 5000

# 3. Training Loop (Forward + Backpropagation)
for epoch in range(1, epochs + 1):
    # Forward pass
    z1 = X @ W1 + b1
    a1 = sigmoid(z1)
    z2 = a1 @ W2 + b2
    y_hat = sigmoid(z2)

    # Loss (MSE)
    loss = np.mean((y - y_hat) ** 2)

    # Backward pass (Chain Rule)
    d_y_hat = (y_hat - y) * (2.0 / len(X))
    d_z2 = d_y_hat * sigmoid_deriv(y_hat)
    d_W2 = a1.T @ d_z2
    d_b2 = np.sum(d_z2, axis=0, keepdims=True)

    d_a1 = d_z2 @ W2.T
    d_z1 = d_a1 * sigmoid_deriv(a1)
    d_W1 = X.T @ d_z1
    d_b1 = np.sum(d_z1, axis=0, keepdims=True)

    # Weight updates
    W2 -= lr * d_W2
    b2 -= lr * d_b2
    W1 -= lr * d_W1
    b1 -= lr * d_b1

    if epoch % 1000 == 0:
        print(f"Epoch {epoch:4d} | Loss: {loss:.6f}")

# 4. Final XOR Predictions
print("\n=== Final XOR Predictions ===")
for inp, target, pred in zip(X, y, y_hat):
    print(f"Input: {inp.astype(int)} | Target: {int(target[0])} | Predicted Prob: {pred[0]:.4f} -> Class: {int(pred[0] >= 0.5)}")

