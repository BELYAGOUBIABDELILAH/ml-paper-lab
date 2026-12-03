"""Rosenblatt (1958) Perceptron replication package."""

from src.evaluate import compute_metrics
from src.model import Perceptron
from src.visualize import plot_decision_boundary, plot_learning_curve

__all__ = [
    "Perceptron",
    "compute_metrics",
    "plot_decision_boundary",
    "plot_learning_curve",
]

# ---
# Author: Abdelilah Belyagoubi
# GitHub: https://github.com/BELYAGOUBIABDELILAH/
# LinkedIn: https://www.linkedin.com/in/belyagoubi/
# Email: belyagoubiabdillah@gmail.com
