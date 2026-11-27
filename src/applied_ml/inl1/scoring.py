"""Uniform per-label scores across the different scikit-learn multi-label APIs."""

from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray


def label_scores(fitted: Any, features: ArrayLike) -> NDArray[np.float64]:  # noqa: ANN401
    """Return one continuous score per sample and label, whatever the estimator.

    Uses ``decision_function`` when available (SVM margins), otherwise
    ``predict_proba``. Native multi-label estimators such as a random forest
    return one probability array per label; the positive-class column of each is
    stacked.

    Args:
        fitted: A fitted estimator or pipeline for a multi-label target.
        features: Samples to score.

    Returns:
        Array of shape ``(n_samples, n_labels)``; higher means more likely listed.
    """
    if hasattr(fitted, "decision_function"):
        return np.asarray(fitted.decision_function(features), dtype=np.float64)
    probabilities = fitted.predict_proba(features)
    if isinstance(probabilities, list):
        return np.column_stack([per_label[:, 1] for per_label in probabilities])
    return np.asarray(probabilities, dtype=np.float64)
