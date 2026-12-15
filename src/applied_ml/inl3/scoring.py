"""Classification scores reported for every INL3 model."""

import numpy as np
from numpy.typing import NDArray
from sklearn.metrics import accuracy_score, f1_score


def classification_scores(
    true_labels: NDArray[np.integer], predicted_labels: NDArray[np.integer]
) -> dict[str, float]:
    """Return accuracy, weighted F1 (the template's metric) and macro F1.

    Args:
        true_labels: Integer class per sample.
        predicted_labels: Predicted integer class per sample.

    Returns:
        ``{"accuracy": ..., "weighted_f1": ..., "macro_f1": ...}``.
    """
    return {
        "accuracy": float(accuracy_score(true_labels, predicted_labels)),
        "weighted_f1": float(
            f1_score(true_labels, predicted_labels, average="weighted")
        ),
        "macro_f1": float(f1_score(true_labels, predicted_labels, average="macro")),
    }
