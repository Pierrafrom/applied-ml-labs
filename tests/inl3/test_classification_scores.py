import numpy as np
import pytest

from applied_ml.inl3.scoring import classification_scores


def test_macro_f1_weighs_rare_classes_like_frequent_ones():
    true_labels = np.array([0] * 8 + [1] * 2)
    predicted = np.array([0] * 8 + [0, 1])

    scores = classification_scores(true_labels, predicted)

    assert scores["accuracy"] == pytest.approx(0.9)
    # class 0: precision 8/9, recall 1 -> F1 16/17; class 1: F1 2/3
    assert scores["macro_f1"] == pytest.approx((16 / 17 + 2 / 3) / 2)
    assert scores["weighted_f1"] == pytest.approx(0.8 * 16 / 17 + 0.2 * 2 / 3)


def test_perfect_predictions_score_one_everywhere():
    labels = np.arange(10)

    assert set(classification_scores(labels, labels).values()) == {1.0}
