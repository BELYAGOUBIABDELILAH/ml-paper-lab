"""Pure NumPy implementation of Rosenblatt (1958) Perceptron."""

import numpy as np


class Perceptron:
    """Single-layer binary Perceptron with online error-correction updates.

    Implements the response-unit (R-unit) linear threshold readout and
    error-corrective reinforcement rule described by Rosenblatt (1958).
    """

    def __init__(self, learning_rate, max_epochs, seed, threshold=0.0):
        """Initialize Perceptron hyperparameters.

        Implements parameter setup for the R-unit threshold (theta) and
        reinforcement step size governing weight value updates in Rosenblatt (1958).
        """
        self.learning_rate = float(learning_rate)
        self.max_epochs = int(max_epochs)
        self.seed = int(seed)
        self.threshold = float(threshold)
        self.weights = None
        self.epochs_to_convergence = None

    def fit(self, X_train, y_train, X_val=None, y_val=None):
        """Train the Perceptron using explicit online sample-by-sample updates.

        Implements Rosenblatt (1958) value-system reinforcement: each stimulus
        activates input units (with bias held at constant 1.0), compares the
        R-unit binary response against the target, and updates each weight via
        w = w + learning_rate * (y_true - y_pred) * x. Runs all max_epochs
        while recording the first 1-based epoch with zero training errors.
        """
        X_tr = np.asarray(X_train, dtype=float)
        y_tr = np.asarray(y_train, dtype=int)
        n_samples, n_features = X_tr.shape

        # Index 0 holds the bias weight (constant input 1.0); 1..n_features hold feature weights.
        self.weights = np.zeros(n_features + 1, dtype=float)
        self.epochs_to_convergence = None

        rng = np.random.default_rng(self.seed)
        train_errors = []
        val_errors = []

        for epoch in range(1, self.max_epochs + 1):
            order = rng.permutation(n_samples)
            for idx in order:
                x_i = np.empty(n_features + 1, dtype=float)
                x_i[0] = 1.0
                x_i[1:] = X_tr[idx]

                net_input = float(np.dot(self.weights, x_i))
                y_pred = 1 if net_input >= self.threshold else 0
                error = int(y_tr[idx]) - y_pred
                self.weights = self.weights + self.learning_rate * error * x_i

            train_err = int(np.sum(self.predict(X_tr) != y_tr))
            train_errors.append(train_err)

            if train_err == 0 and self.epochs_to_convergence is None:
                self.epochs_to_convergence = epoch

            if X_val is not None and y_val is not None:
                X_v = np.asarray(X_val, dtype=float)
                y_v = np.asarray(y_val, dtype=int)
                val_err = int(np.sum(self.predict(X_v) != y_v))
                val_errors.append(val_err)

        if self.epochs_to_convergence is None:
            self.epochs_to_convergence = self.max_epochs

        return {"train_errors": train_errors, "val_errors": val_errors}

    def predict(self, X):
        """Predict binary class labels (0 or 1) for input samples.

        Implements the fixed-threshold R-unit decision rule from Rosenblatt (1958):
        outputs 1 when weighted excitation meets or exceeds threshold, else 0.
        """
        if self.weights is None:
            raise RuntimeError("Model must be fitted before calling predict().")

        X_arr = np.asarray(X, dtype=float)
        X_bias = np.column_stack([np.ones(X_arr.shape[0], dtype=float), X_arr])
        net_input = X_bias @ self.weights
        return (net_input >= self.threshold).astype(int)

    def score(self, X, y):
        """Compute classification accuracy on samples X against true labels y.

        Implements empirical recognition accuracy P(correct response), matching
        the response-accuracy evaluation framework in Rosenblatt (1958).
        """
        y_arr = np.asarray(y, dtype=int)
        preds = self.predict(X)
        return float(np.mean(preds == y_arr))


# ---
# Author: Abdelilah Belyagoubi
# GitHub: https://github.com/BELYAGOUBIABDELILAH/
# LinkedIn: https://www.linkedin.com/in/belyagoubi/
# Email: belyagoubiabdillah@gmail.com
