# The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain

**Paper:** [Psychological Review, Vol. 65, No. 6 (1958), DOI: 10.1037/h0042519](https://doi.org/10.1037/h0042519)  
**Authors:** Frank Rosenblatt  
**Year:** 1958  
**Status:** ✅ Complete  

---

## What This Paper Does
Formulates the perceptron model and the theory of statistical separability, deriving analytical equations (`P_a`, `P`, and `P_{g\infty}`) for random networks of sensory (S), association (A), and response (R) units. Evaluates learning curves and asymptotic generalization in theoretical environments and IBM 704 simulations.

## My Implementation
- `src/model.py`: Pure NumPy `Perceptron` implementing the R-unit linear threshold readout and online error-correction rule `w = w + learning_rate * (y_true - y_pred) * x` with bias treated as an extra weight (`1.0` constant input).
- `src/evaluate.py`: Manual NumPy binary classification metrics (`accuracy`, `precision`, `recall`, `f1`).
- `src/visualize.py`: Decision boundary and epoch error-curve plots saved at `dpi=150`.
- `src/train.py`: Config-driven training pipeline (`configs/baseline.yaml`, `seed: 42`) using Fisher's Iris binary subset (classes `0` and `1`, features `0` and `1`) with a stratified 70/15/15 split and train-only `StandardScaler`.

## Results

### Replication Metrics (`configs/baseline.yaml`, `seed: 42`)
| Metric | Value | Notes |
|---|---|---|
| Test Accuracy | 1.0000 | 15/15 test samples |
| Test Precision | 1.0000 | Pure NumPy (`src/evaluate.py`) |
| Test Recall | 1.0000 | Pure NumPy (`src/evaluate.py`) |
| Test F1 | 1.0000 | Pure NumPy (`src/evaluate.py`) |
| Epochs to Convergence | 2 | Out of 50 max epochs |
| Training Time (s) | 0.014728 | CPU (AMD64, Python 3.14.4) |

### Reference Values from Original Paper (`analysis.md`, `[VERIFIED]`)
| Original Paper Metric | Reported Value | Comparability |
|---|---|---|
| Asymptotic generalization probability (`N_e = 500`) | 0.998 | Directionally comparable (synthetic IBM 704 stimuli vs Iris binary proxy) |
| Asymptotic generalization probability (`N_e = 200`) | 0.964 | Directionally comparable |
| Asymptotic generalization probability (`N_e = 100`) | 0.887 | Directionally comparable |

## Execution
![Decision Boundary](results/figures/decision_boundary.png)

![Learning Curve](results/figures/learning_curve.png)

## How to Reproduce
```bash
pip install -r requirements.txt
python -m src.train --config configs/baseline.yaml
```

Run unit tests:
```bash
python -m pytest tests/ -v
```

## Differences from the Original
1. **Compute platform**: Original paper analyzed mathematical probability distributions and ran IBM 704 simulations (paired with the electromechanical Mark I hardware); this replication runs pure NumPy on CPU.
2. **Inputs and dataset**: Original inputs were retinal illumination patterns passed through focalized `A1` and random `AII` association layers; this replication uses 2 standardized Iris tabular features (`sepal length (cm)` and `sepal width (cm)`) across classes `0` (setosa) and `1` (versicolor).
3. **See also**: Full comparison in `reproduction_report.md` and paper notes in `paper.md`.

---
Author: Abdelilah Belyagoubi
GitHub: https://github.com/BELYAGOUBIABDELILAH/
LinkedIn: https://www.linkedin.com/in/belyagoubi/
Email: belyagoubiabdillah@gmail.com
