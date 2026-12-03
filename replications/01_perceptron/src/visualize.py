"""Visualization utilities for the Rosenblatt (1958) Perceptron replication."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def plot_decision_boundary(
    model,
    X_test,
    y_test,
    path,
    feature_names=("sepal length (cm)", "sepal width (cm)"),
    class_names=("setosa", "versicolor"),
):
    """Plot 2D test points and the learned linear Perceptron decision boundary."""
    X_arr = np.asarray(X_test, dtype=float)
    y_arr = np.asarray(y_test, dtype=int)

    x1_min, x1_max = X_arr[:, 0].min(), X_arr[:, 0].max()
    x2_min, x2_max = X_arr[:, 1].min(), X_arr[:, 1].max()
    x1_pad = max((x1_max - x1_min) * 0.2, 0.5)
    x2_pad = max((x2_max - x2_min) * 0.2, 0.5)

    xx1, xx2 = np.meshgrid(
        np.linspace(x1_min - x1_pad, x1_max + x1_pad, 250),
        np.linspace(x2_min - x2_pad, x2_max + x2_pad, 250),
    )
    grid = np.column_stack([xx1.ravel(), xx2.ravel()])
    preds = model.predict(grid).reshape(xx1.shape)

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.contourf(xx1, xx2, preds, alpha=0.25, levels=[-0.5, 0.5, 1.5], colors=["#1f77b4", "#d62728"])

    # Draw explicit hyperplane w0 + w1*x1 + w2*x2 = threshold
    w0 = model.weights[0]
    w1, w2 = model.weights[1], model.weights[2]
    x1_line = np.array([x1_min - x1_pad, x1_max + x1_pad])
    if abs(w2) > 1e-12:
        x2_line = (model.threshold - w0 - w1 * x1_line) / w2
        ax.plot(x1_line, x2_line, color="black", linestyle="--", linewidth=1.8, label="Decision boundary")
    elif abs(w1) > 1e-12:
        x1_vert = (model.threshold - w0) / w1
        ax.axvline(x1_vert, color="black", linestyle="--", linewidth=1.8, label="Decision boundary")

    colors = ["#1f77b4", "#d62728"]
    markers = ["o", "s"]
    for cls_idx in (0, 1):
        mask = y_arr == cls_idx
        label = f"Class {cls_idx} ({class_names[cls_idx]})" if cls_idx < len(class_names) else f"Class {cls_idx}"
        ax.scatter(
            X_arr[mask, 0],
            X_arr[mask, 1],
            c=colors[cls_idx],
            marker=markers[cls_idx],
            edgecolors="black",
            s=55,
            label=label,
        )

    ax.set_xlim(x1_min - x1_pad, x1_max + x1_pad)
    ax.set_ylim(x2_min - x2_pad, x2_max + x2_pad)
    ax.set_xlabel(f"{feature_names[0]} (standardized)")
    ax.set_ylabel(f"{feature_names[1]} (standardized)")
    ax.set_title("Perceptron Decision Boundary — Iris Binary (Rosenblatt, 1958)")
    ax.legend(loc="best")
    ax.grid(True, linestyle=":", alpha=0.5)

    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def plot_learning_curve(history, path):
    """Plot training and validation misclassification counts across epochs."""
    train_errors = history.get("train_errors", [])
    val_errors = history.get("val_errors", [])
    epochs = np.arange(1, len(train_errors) + 1)

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(epochs, train_errors, marker="o", markersize=3, linewidth=1.8, color="#1f77b4", label="train errors")
    if val_errors:
        ax.plot(epochs, val_errors, marker="s", markersize=3, linewidth=1.8, color="#ff7f0e", label="val errors")

    ax.set_xlabel("Epoch")
    ax.set_ylabel("Number of misclassifications")
    ax.set_title("Perceptron Learning Curve — Errors per Epoch")
    ax.legend(loc="best")
    ax.grid(True, linestyle=":", alpha=0.5)

    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


# ---
# Author: Abdelilah Belyagoubi
# GitHub: https://github.com/BELYAGOUBIABDELILAH/
# LinkedIn: https://www.linkedin.com/in/belyagoubi/
# Email: belyagoubiabdillah@gmail.com
