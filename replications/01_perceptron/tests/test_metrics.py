"""Unit tests for pure NumPy classification metrics."""

import sys
from pathlib import Path

import numpy as np
import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.evaluate import compute_metrics


def test_perfect_accuracy():
    """All correct predictions must return accuracy=1.0, precision=1.0, recall=1.0."""
    y_true = np.array([0, 1, 0, 1, 1, 0])
    y_pred = np.array([0, 1, 0, 1, 1, 0])
    metrics = compute_metrics(y_true, y_pred)
    assert metrics["accuracy"] == pytest.approx(1.0)
    assert metrics["precision"] == pytest.approx(1.0)
    assert metrics["recall"] == pytest.approx(1.0)
    assert metrics["f1"] == pytest.approx(1.0)


def test_zero_accuracy():
    """All wrong predictions must return accuracy=0.0."""
    y_true = np.array([0, 0, 1, 1])
    y_pred = np.array([1, 1, 0, 0])
    metrics = compute_metrics(y_true, y_pred)
    assert metrics["accuracy"] == pytest.approx(0.0)


def test_known_values():
    """Fixed y_true and y_pred must match exact hand-calculated F1."""
    # TP=2, FP=1, FN=2, TN=1 -> accuracy=3/6=0.5, precision=2/3, recall=2/4=0.5, f1=4/7
    y_true = np.array([1, 1, 1, 1, 0, 0])
    y_pred = np.array([1, 1, 0, 0, 1, 0])
    metrics = compute_metrics(y_true, y_pred)

    expected_accuracy = 3.0 / 6.0
    expected_precision = 2.0 / 3.0
    expected_recall = 2.0 / 4.0
    expected_f1 = 2.0 * expected_precision * expected_recall / (expected_precision + expected_recall)

    assert metrics["accuracy"] == pytest.approx(expected_accuracy)
    assert metrics["precision"] == pytest.approx(expected_precision)
    assert metrics["recall"] == pytest.approx(expected_recall)
    assert metrics["f1"] == pytest.approx(expected_f1)


# ---
# Author: Abdelilah Belyagoubi
# GitHub: https://github.com/BELYAGOUBIABDELILAH/
# LinkedIn: https://www.linkedin.com/in/belyagoubi/
# Email: belyagoubiabdillah@gmail.com
