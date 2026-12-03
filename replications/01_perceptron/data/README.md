# Dataset: Iris Binary Proxy

## Source and License
- **Original Dataset**: Fisher's Iris dataset (R. A. Fisher, 1936, "The use of multiple measurements in taxonomic problems").
- **Distribution**: Bundled in `scikit-learn` (`sklearn.datasets.load_iris`), originally archived at the UCI Machine Learning Repository.
- **License**: UCI Machine Learning Repository distributes Iris under CC BY 4.0; the `scikit-learn` distribution is covered by BSD-3-Clause.

## How to Obtain
No manual download is required. Running the training script fetches the dataset locally from `scikit-learn`:

```bash
python -m src.train --config configs/baseline.yaml
```

## Proxy Subset Configuration
Rosenblatt's (1958) synthetic IBM 704 environments (random illumination points and geometric figures such as squares, circles, and triangles) are not distributed as a standard public dataset. This replication uses a binary subset of Iris as a clean 2D proxy:

- **Classes kept**: `0` (Iris-setosa, 50 samples) and `1` (Iris-versicolor, 50 samples). Total: 100 samples.
- **Features kept**: `0` (`sepal length (cm)`) and `1` (`sepal width (cm)`).
- **Split (seed 42, stratified)**: 70 train / 15 validation / 15 test.
- **Preprocessing**: `StandardScaler` is fit on the 70 training samples only, then applied to validation and test splits to prevent data leakage.

---
Author: Abdelilah Belyagoubi
GitHub: https://github.com/BELYAGOUBIABDELILAH/
LinkedIn: https://www.linkedin.com/in/belyagoubi/
Email: belyagoubiabdillah@gmail.com
