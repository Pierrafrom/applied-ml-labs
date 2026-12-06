import numpy as np
import pytest
from sklearn.cluster import KMeans

from applied_ml.inl2.evaluation import dunn_index, subsample_stability


def two_blobs():
    generator = np.random.default_rng(0)
    first = generator.normal(0.0, 0.1, size=(50, 2))
    second = generator.normal(10.0, 0.1, size=(50, 2))
    return np.vstack([first, second]), np.repeat([0, 1], 50)


def test_dunn_index_matches_hand_computation():
    points = np.array([[0.0, 0.0], [1.0, 0.0], [5.0, 0.0], [7.0, 0.0]])
    labels = np.array([0, 0, 1, 1])

    # separation 5 - 1 = 4, largest diameter 7 - 5 = 2
    assert dunn_index(points, labels) == pytest.approx(2.0)


def test_dunn_index_ignores_noise_points():
    points = np.array([[0.0, 0.0], [1.0, 0.0], [5.0, 0.0], [7.0, 0.0], [3.0, 0.0]])
    labels = np.array([0, 0, 1, 1, -1])

    assert dunn_index(points, labels) == pytest.approx(2.0)


def test_dunn_index_needs_two_clusters():
    with pytest.raises(ValueError, match="two clusters"):
        dunn_index(np.zeros((3, 2)), np.array([0, 0, -1]))


def test_stability_is_perfect_on_well_separated_blobs():
    points, labels = two_blobs()

    def fit_predict(subsample):
        return KMeans(n_clusters=2, n_init=10, random_state=0).fit_predict(subsample)

    scores = subsample_stability(fit_predict, points, labels, n_rounds=5)

    assert scores.shape == (5,)
    assert np.allclose(scores, 1.0)
