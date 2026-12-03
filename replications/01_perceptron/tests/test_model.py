"""Unit tests for the pure NumPy Rosenblatt (1958) Perceptron."""

import sys
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.model import Perceptron


def test_weights_shape():
    """After fitting, weights shape must equal (n_features + 1,)."""
    X = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
    y = np.array([0, 0, 0, 1])
    model = Perceptron(learning_rate=0.1, max_epochs=20, seed=42)
    model.fit(X, y)
    assert model.weights is not None
    assert model.weights.shape == (X.shape[1] + 1,)


def test_predict_binary():
    """predict() must return only integer class labels 0 or 1."""
    X = np.array([[-2.0, -1.0], [-1.0, -2.0], [2.0, 1.0], [1.0, 2.0]])
    y = np.array([0, 0, 1, 1])
    model = Perceptron(learning_rate=0.1, max_epochs=20, seed=42)
    model.fit(X, y)
    preds = model.predict(X)
    assert set(np.unique(preds)).issubset({0, 1})
    assert np.issubdtype(preds.dtype, np.integer)


def test_loss_decreases():
    """Train errors at epoch 20 must be less than or equal to train errors at epoch 1."""
    # Linearly separable points shifted away from the origin so epoch 1 ends with >0 errors.
    X = np.array(
        [
            [5.0, 1.0],
            [5.2, 1.1],
            [5.4, 0.9],
            [5.6, 1.2],
            [5.1, 2.0],
            [5.3, 2.1],
            [5.5, 1.9],
            [5.7, 2.2],
        ]
    )
    y = np.array([0, 0, 0, 0, 1, 1, 1, 1])

    model = Perceptron(learning_rate=0.1, max_epochs=25, seed=42)
    history = model.fit(X, y)
    assert len(history["train_errors"]) >= 20
    assert history["train_errors"][0] > 0
    assert history["train_errors"][19] <= history["train_errors"][0]


def test_linearly_separable():
    """Perceptron must achieve 1.0 accuracy on a linearly separable dataset."""
    X = np.array(
        [
            [-2.0, -2.0],
            [-1.5, -1.0],
            [-1.0, -1.5],
            [1.5, 1.0],
            [1.0, 1.5],
            [2.0, 2.0],
        ]
    )
    y = np.array([0, 0, 0, 1, 1, 1])
    model = Perceptron(learning_rate=0.1, max_epochs=30, seed=42)
    model.fit(X, y)
    assert model.score(X, y) == 1.0


def test_seed_reproducibility():
    """Two Perceptron runs with identical seed must produce identical weights."""
    rng = np.random.default_rng(7)
    X = rng.normal(size=(30, 2))
    y = (X[:, 0] + X[:, 1] > 0.0).astype(int)

    model_a = Perceptron(learning_rate=0.1, max_epochs=25, seed=42)
    model_b = Perceptron(learning_rate=0.1, max_epochs=25, seed=42)
    model_a.fit(X, y)
    model_b.fit(X, y)

    assert np.array_equal(model_a.weights, model_b.weights)


# ---
# Author: Abdelilah Belyagoubi
# GitHub: https://github.com/BELYAGOUBIABDELILAH/
# LinkedIn: https://www.linkedin.com/in/belyagoubi/
# Email: belyagoubiabdillah@gmail.com
