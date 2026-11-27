import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.svm import LinearSVC

from applied_ml.inl1.scoring import label_scores

FEATURES = np.array([[0.0], [1.0], [2.0], [3.0], [4.0], [5.0]])
LABELS = np.array([[1, 0], [1, 0], [1, 1], [0, 1], [0, 1], [0, 1]])


def test_label_scores_has_one_column_per_label_for_every_estimator_family():
    estimators = [
        OneVsRestClassifier(LogisticRegression()),
        OneVsRestClassifier(LinearSVC()),
        RandomForestClassifier(n_estimators=5, random_state=0),
    ]
    for estimator in estimators:
        scores = label_scores(estimator.fit(FEATURES, LABELS), FEATURES)
        assert scores.shape == (6, 2)


def test_label_scores_ranks_positive_samples_higher_for_native_forest():
    forest = RandomForestClassifier(n_estimators=20, random_state=0)
    scores = label_scores(forest.fit(FEATURES, LABELS), FEATURES)

    assert scores[0, 0] > scores[5, 0]
