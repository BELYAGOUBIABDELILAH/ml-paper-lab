"""Config-driven training pipeline for Rosenblatt (1958) Perceptron."""

import argparse
import json
import platform
import random
import time
from pathlib import Path

import numpy as np
import yaml
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from src.evaluate import compute_metrics
from src.model import Perceptron
from src.visualize import plot_decision_boundary, plot_learning_curve


def load_config(config_path):
    """Load YAML experiment configuration from disk."""
    with open(config_path, "r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def run_training(config_path):
    """Execute the 10-step Perceptron training, evaluation, and reporting pipeline."""
    # 1. Load config from YAML
    config = load_config(config_path)

    # 2. Set seed for Python and NumPy
    seed = int(config["seed"])
    random.seed(seed)
    np.random.seed(seed)

    # 3. Load Iris and keep configured classes and features
    dataset_cfg = config["dataset"]
    classes = list(dataset_cfg["classes"])
    features = list(dataset_cfg["features"])

    iris = load_iris()
    mask = np.isin(iris.target, classes)
    X_raw = iris.data[mask][:, features]
    y_raw = iris.target[mask]
    y_binary = np.array([classes.index(int(label)) for label in y_raw], dtype=int)

    feature_names = [iris.feature_names[idx] for idx in features]
    class_names = [str(iris.target_names[c]) for c in classes]

    # 4. Stratified split into train / val / test before scaling to avoid data leakage
    val_ratio = float(dataset_cfg["val_ratio"])
    test_ratio = float(dataset_cfg["test_ratio"])
    holdout_ratio = val_ratio + test_ratio
    test_portion = test_ratio / holdout_ratio

    X_train, X_temp, y_train, y_temp = train_test_split(
        X_raw,
        y_binary,
        test_size=holdout_ratio,
        random_state=seed,
        stratify=y_binary,
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp,
        y_temp,
        test_size=test_portion,
        random_state=seed,
        stratify=y_temp,
    )

    # 5. Fit StandardScaler on X_train only, then transform train/val/test
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_val_scaled = scaler.transform(X_val)
    X_test_scaled = scaler.transform(X_test)

    # 6. Train Perceptron
    model_cfg = config["model"]
    model = Perceptron(
        learning_rate=model_cfg["learning_rate"],
        max_epochs=model_cfg["max_epochs"],
        seed=seed,
        threshold=model_cfg["threshold"],
    )
    start_time = time.perf_counter()
    history = model.fit(X_train_scaled, y_train, X_val=X_val_scaled, y_val=y_val)
    training_time_seconds = time.perf_counter() - start_time

    # 7. Evaluate on test set using pure NumPy metrics
    y_test_pred = model.predict(X_test_scaled)
    test_metrics = compute_metrics(y_test, y_test_pred)

    # 8. Save decision boundary and learning curve figures
    output_cfg = config["output"]
    figures_dir = Path(output_cfg["figures_path"])
    plot_decision_boundary(
        model,
        X_test_scaled,
        y_test,
        figures_dir / "decision_boundary.png",
        feature_names=feature_names,
        class_names=class_names,
    )
    plot_learning_curve(history, figures_dir / "learning_curve.png")

    # 9. Write results/metrics.json
    metrics_payload = {
        "project": "01_perceptron",
        "paper": "The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain (Rosenblatt, 1958)",
        "seed": seed,
        "dataset": {
            "name": dataset_cfg["name"],
            "classes": classes,
            "features": features,
            "feature_names": feature_names,
            "total_samples": int(len(y_binary)),
        },
        "config": config,
        "split": {
            "train": int(len(y_train)),
            "val": int(len(y_val)),
            "test": int(len(y_test)),
        },
        "metrics": {
            "test_accuracy": test_metrics["accuracy"],
            "test_precision": test_metrics["precision"],
            "test_recall": test_metrics["recall"],
            "test_f1": test_metrics["f1"],
            "hardware": f"CPU ({platform.machine() or platform.processor()}, Python {platform.python_version()})",
            "training_time_seconds": round(float(training_time_seconds), 6),
            "epochs_to_convergence": int(model.epochs_to_convergence),
        },
    }

    metrics_path = Path(output_cfg["metrics_path"])
    metrics_path.parent.mkdir(parents=True, exist_ok=True)
    with open(metrics_path, "w", encoding="utf-8") as handle:
        json.dump(metrics_payload, handle, indent=2)

    # 10. Print final test metrics
    print(f"Test Accuracy:  {test_metrics['accuracy']:.4f}")
    print(f"Test Precision: {test_metrics['precision']:.4f}")
    print(f"Test Recall:    {test_metrics['recall']:.4f}")
    print(f"Test F1:        {test_metrics['f1']:.4f}")
    print(f"Epochs to convergence: {model.epochs_to_convergence}")

    return metrics_payload


def main():
    """CLI entry point for Perceptron training."""
    parser = argparse.ArgumentParser(description="Train Rosenblatt (1958) Perceptron.")
    parser.add_argument("--config", required=True, help="Path to YAML configuration file.")
    args = parser.parse_args()
    run_training(args.config)


if __name__ == "__main__":
    main()


# ---
# Author: Abdelilah Belyagoubi
# GitHub: https://github.com/BELYAGOUBIABDELILAH/
# LinkedIn: https://www.linkedin.com/in/belyagoubi/
# Email: belyagoubiabdillah@gmail.com
