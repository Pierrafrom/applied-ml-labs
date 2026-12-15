"""Image preprocessing for the INL3 networks: Sobel edge features and split."""

import numpy as np
from numpy.typing import NDArray
from scipy.ndimage import sobel
from sklearn.model_selection import train_test_split

PIXEL_MAX = 255.0
# Sobel weights 1 + 2 + 1 on each side of the kernel, so one axis responds with at
# most 4 * 255; the magnitude peaks when both axes do.
SOBEL_AXIS_MAX = 4.0 * PIXEL_MAX
EDGE_MAGNITUDE_MAX = float(np.hypot(SOBEL_AXIS_MAX, SOBEL_AXIS_MAX))
IMAGE_ROWS_AXIS = 0
IMAGE_COLUMNS_AXIS = 1


def extract_edge_features(images: NDArray[np.uint8]) -> NDArray[np.float32]:
    """Return the Sobel gradient magnitude of each image.

    The filter runs on float copies, image by image, along both axes: on the raw
    ``uint8`` images negative responses wrap around, and one axis alone misses the
    edges parallel to it. A 3-D Sobel call is avoided on purpose, since it would
    also smooth across neighbouring images of the batch.

    Args:
        images: Grey images, shape ``(n_images, height, width)``, values 0 to 255.

    Returns:
        Magnitudes, same shape, between 0 and ``EDGE_MAGNITUDE_MAX``.
    """
    pixels = images.astype(np.float32)
    magnitudes = np.empty_like(pixels)
    for index, image in enumerate(pixels):
        magnitudes[index] = np.hypot(
            sobel(image, axis=IMAGE_ROWS_AXIS), sobel(image, axis=IMAGE_COLUMNS_AXIS)
        )
    return magnitudes


def stratified_validation_split[T: np.generic](
    features: NDArray[T],
    labels: NDArray[np.integer],
    validation_fraction: float,
    seed: int,
) -> tuple[NDArray[T], NDArray[T], NDArray[np.integer], NDArray[np.integer]]:
    """Hold out a validation set with the same class proportions as the input.

    Args:
        features: One row (or image) per sample.
        labels: Integer class per sample.
        validation_fraction: Share of the samples held out, between 0 and 1.
        seed: Seed of the shuffle, so every model sees the same split.

    Returns:
        ``(fit_features, validation_features, fit_labels, validation_labels)``.
    """
    fit_x, validation_x, fit_y, validation_y = train_test_split(
        features,
        labels,
        test_size=validation_fraction,
        stratify=labels,
        random_state=seed,
    )
    return fit_x, validation_x, fit_y, validation_y
