"""Clustering evaluation helpers missing from scikit-learn (INL2)."""

from collections.abc import Callable
from itertools import combinations

import numpy as np
from numpy.typing import NDArray
from scipy.spatial.distance import cdist, pdist
from sklearn.metrics import adjusted_rand_score

NOISE_LABEL = -1


def dunn_index(features: NDArray[np.float64], labels: NDArray[np.int_]) -> float:
    """Return the Dunn index: smallest inter-cluster distance over largest diameter.

    Distances are computed cluster by cluster, so no full distance matrix is built.
    DBSCAN noise points (label -1) are ignored.

    Args:
        features: Points, shape ``(n_samples, n_features)``.
        labels: Cluster label per point.

    Returns:
        The Dunn index; higher means compact, well-separated clusters.

    Raises:
        ValueError: If fewer than two clusters remain once noise is removed.
    """
    clusters = [
        features[labels == label] for label in np.unique(labels) if label != NOISE_LABEL
    ]
    if len(clusters) < 2:  # noqa: PLR2004 (a separation needs two clusters)
        msg = "The Dunn index needs at least two clusters"
        raise ValueError(msg)
    largest_diameter = max(
        (float(pdist(cluster).max()) for cluster in clusters if len(cluster) > 1),
        default=0.0,
    )
    smallest_separation = min(
        float(cdist(first, second).min()) for first, second in combinations(clusters, 2)
    )
    return (
        smallest_separation / largest_diameter if largest_diameter > 0 else float("inf")
    )


def subsample_stability(
    fit_predict: Callable[[NDArray[np.float64]], NDArray[np.int_]],
    features: NDArray[np.float64],
    reference_labels: NDArray[np.int_],
    n_rounds: int = 20,
    fraction: float = 0.8,
    seed: int = 42,
) -> NDArray[np.float64]:
    """Measure how well a clustering is reproduced on random subsamples.

    Each round refits the model on a random subsample (without replacement) and
    compares its labels with the reference labels of the same points by the
    adjusted Rand index, which ignores how clusters are numbered.

    Args:
        fit_predict: Fits a fresh model on the given points and returns their labels.
        features: All points, shape ``(n_samples, n_features)``.
        reference_labels: Labels of the model fitted on all points.
        n_rounds: Number of subsamples.
        fraction: Share of the points in each subsample.
        seed: Seed of the subsample draws.

    Returns:
        One adjusted Rand index per round.
    """
    generator = np.random.default_rng(seed)
    size = round(fraction * len(features))
    scores = np.empty(n_rounds)
    for round_index in range(n_rounds):
        rows = generator.choice(len(features), size=size, replace=False)
        scores[round_index] = adjusted_rand_score(
            reference_labels[rows], fit_predict(features[rows])
        )
    return scores
