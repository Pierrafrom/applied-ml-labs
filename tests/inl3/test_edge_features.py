import numpy as np
import pytest

from applied_ml.inl3.preprocessing import (
    EDGE_MAGNITUDE_MAX,
    extract_edge_features,
    stratified_validation_split,
)


def step_image(*, vertical: bool) -> np.ndarray:
    image = np.zeros((8, 8), dtype=np.uint8)
    if vertical:
        image[:, 4:] = 255
    else:
        image[4:, :] = 255
    return image


@pytest.mark.parametrize("vertical", [True, False])
def test_edges_of_both_orientations_are_detected(vertical):
    edges = extract_edge_features(step_image(vertical=vertical)[np.newaxis])

    assert edges.max() == pytest.approx(4 * 255)


def test_falling_edges_keep_their_strength():
    rising = step_image(vertical=True)
    falling = 255 - rising

    np.testing.assert_allclose(
        extract_edge_features(falling[np.newaxis]),
        extract_edge_features(rising[np.newaxis]),
    )


def test_images_of_a_batch_do_not_blur_into_each_other():
    image = step_image(vertical=True)
    batch = np.stack([np.zeros_like(image), image, np.zeros_like(image)])

    edges = extract_edge_features(batch)

    assert edges[0].max() == 0
    np.testing.assert_allclose(edges[1], extract_edge_features(image[np.newaxis])[0])


def test_magnitude_stays_below_its_theoretical_maximum():
    generator = np.random.default_rng(0)
    images = generator.integers(0, 256, size=(20, 28, 28), dtype=np.uint8)
    checkerboard = (np.indices((28, 28)).sum(axis=0) % 2 * 255).astype(np.uint8)

    edges = extract_edge_features(np.vstack([images, checkerboard[np.newaxis]]))

    assert edges.dtype == np.float32
    assert edges.min() >= 0
    assert edges.max() <= EDGE_MAGNITUDE_MAX + 1e-3


def test_validation_split_keeps_class_proportions_and_is_disjoint():
    labels = np.repeat(np.arange(4), [100, 200, 300, 400])
    features = np.arange(len(labels))

    fit_x, val_x, fit_y, val_y = stratified_validation_split(features, labels, 0.1, 0)

    assert np.bincount(val_y).tolist() == [10, 20, 30, 40]
    assert len(fit_x) == 900
    assert set(fit_x).isdisjoint(val_x)
    np.testing.assert_array_equal(labels[fit_x], fit_y)


def test_validation_split_is_reproducible_with_a_seed():
    labels = np.repeat(np.arange(2), 50)
    features = np.arange(100)

    first = stratified_validation_split(features, labels, 0.2, 42)
    second = stratified_validation_split(features, labels, 0.2, 42)

    np.testing.assert_array_equal(first[1], second[1])
