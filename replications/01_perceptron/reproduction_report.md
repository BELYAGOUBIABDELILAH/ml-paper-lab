# Reproduction Report: Rosenblatt (1958) Perceptron

## Scope of This Reproduction
This replication implements the single-layer binary Perceptron in pure NumPy (`src/model.py`), manual binary classification metrics (`src/evaluate.py`), and a config-driven training pipeline (`src/train.py`, `configs/baseline.yaml`) evaluated on a linearly separable binary subset of Fisher's Iris dataset.

## Deviations from the Original Paper
1. **Compute platform (Mark I / IBM 704 vs NumPy on CPU)**: Rosenblatt (1958) derived probabilistic curves analytically, ran simulations on an IBM 704 mainframe, and paired the theory with the electromechanical Mark I Perceptron hardware (motorized potentiometers). This replication runs deterministic 64-bit floating-point NumPy operations on a standard CPU (`CPU (AMD64, Python 3.14.4)`).
2. **Input representation (Photoreceptor retina vs Iris tabular features)**: The original model projected binary retinal illumination patterns (S-points) through focalized A1 and random AII association layers before reaching response units (R-units). This replication feeds two standardized continuous measurements (`sepal length (cm)` and `sepal width (cm)`) directly into the R-unit linear threshold classifier.
3. **Dataset (Private synthetic stimuli vs Iris binary proxy)**: The original paper evaluated synthetic ideal and differentiated environments (squares, circles, and triangles) whose exact bitmaps and coordinates are not publicly archived. We use Iris classes `0` (setosa) and `1` (versicolor) as a reproducible, linearly separable 2D proxy with a stratified 70/15/15 split (70 train, 15 validation, 15 test) under `seed = 42`.
4. **Learning dynamics (Value systems vs online error correction)**: The 1958 paper analyzed alpha, beta, and gamma value systems for A-unit reinforcement. Our code implements the deterministic online error-correction rule `w = w + learning_rate * (y_true - y_pred) * x` with bias handled via constant input `1.0`.

## Comparability Assessment
The original asymptotic generalization probabilities and our Iris test results are **directionally comparable**, not numerically equivalent. Both settings verify the same core mechanism: when two stimulus classes are separable in the effective feature space, iterative local updates converge quickly to near-perfect or perfect generalization on unseen test inputs. Direct numeric parity cannot be claimed because input dimensionality, random projection layers (`A1`/`AII`), and sample counts differ completely.

## Original Paper vs Replication Results

### Original Paper Reported Values (from Phase A `analysis.md`)
| Metric | Original Value | Source Status |
|---|---|---|
| Asymptotic generalization probability (`N_e = 500`) | 0.998 | `[VERIFIED]` in `analysis.md` |
| Asymptotic generalization probability (`N_e = 200`) | 0.964 | `[VERIFIED]` in `analysis.md` |
| Asymptotic generalization probability (`N_e = 100`) | 0.887 | `[VERIFIED]` in `analysis.md` |

### This Run (`configs/baseline.yaml`, `seed = 42`)
| Metric | Value | Source |
|---|---|---|
| Test Accuracy | 1.0000 | `results/metrics.json` |
| Test Precision | 1.0000 | `results/metrics.json` |
| Test Recall | 1.0000 | `results/metrics.json` |
| Test F1 | 1.0000 | `results/metrics.json` |
| Epochs to Convergence | 2 (of 50 max epochs) | `results/metrics.json` |
| Training Time | 0.014728 s | `results/metrics.json` |
| Split Sizes | 70 train / 15 val / 15 test | `results/metrics.json` |

## Observations from Training
At `seed = 42` with `learning_rate = 0.1` and `threshold = 0.0`, the model starts with zero weights, reduces training misclassifications to 2 at the end of epoch 1, and reaches 0 training errors and 0 validation errors at epoch 2. Because `y_true - y_pred = 0` for all 70 training samples from epoch 2 onward, running through all 50 configured epochs preserves the exact separating hyperplane and achieves 15/15 correct predictions on the held-out test set.

---
Author: Abdelilah Belyagoubi
GitHub: https://github.com/BELYAGOUBIABDELILAH/
LinkedIn: https://www.linkedin.com/in/belyagoubi/
Email: belyagoubiabdillah@gmail.com
