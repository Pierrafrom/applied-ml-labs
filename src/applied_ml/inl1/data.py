"""Load and clean the FIFA 18 data for the position prediction task (INL1)."""

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

OUTFIELD_POSITIONS: tuple[str, ...] = (
    "CAM", "CB", "CDM", "CF", "CM", "LB", "LM",
    "LW", "LWB", "RB", "RM", "RW", "RWB", "ST",
)  # fmt: skip
GOALKEEPER = "GK"
ATTRIBUTES_FILE = "PlayerAttributeData.csv"
POSITIONS_FILE = "CompleteDataset.csv"
# Some cells hold a base value followed by a signed delta ("81+1", "66-5"); the
# delta is undocumented in the dataset, so only the base value is kept.
_MODIFIER_SUFFIX = r"(?<=\d)[+-]\d+$"


@dataclass(frozen=True)
class PositionDataset:
    """Features and multi-hot position labels of the outfield players.

    Attributes:
        features: One row per player (indexed by ``ID``), one integer column per
            playing attribute.
        labels: Multi-hot matrix with the same index, one 0/1 column per position
            in ``OUTFIELD_POSITIONS``.
    """

    features: pd.DataFrame
    labels: pd.DataFrame


def _to_base_integer(column: pd.Series) -> pd.Series:
    """Convert an attribute column to integers, dropping ``+n`` / ``-n`` modifiers.

    Args:
        column: Raw attribute values, possibly strings such as ``"81+1"``.

    Returns:
        The base values as integers.

    Raises:
        ValueError: If a value is missing or not numeric once modifiers are removed.
    """
    base = pd.to_numeric(
        column.astype("string").str.replace(_MODIFIER_SUFFIX, "", regex=True),
        errors="coerce",
    )
    if base.isna().any():
        msg = f"Column {column.name!r} has missing or non-numeric values"
        raise ValueError(msg)
    return base.astype(int)


def _multi_hot(listed: pd.Series) -> pd.DataFrame:
    """Turn lists of positions into a 0/1 matrix over ``OUTFIELD_POSITIONS``.

    Args:
        listed: Per player, the list of listed positions.

    Returns:
        One row per player (same index and order), one integer column per position.

    Raises:
        ValueError: If a player lists a position outside ``OUTFIELD_POSITIONS``.
    """
    exploded = listed.explode()
    unknown = sorted(set(exploded) - set(OUTFIELD_POSITIONS))
    if unknown:
        msg = f"Unexpected positions: {unknown}"
        raise ValueError(msg)
    indicators = pd.get_dummies(exploded).groupby(level=0).max()
    return indicators.reindex(
        index=listed.index, columns=list(OUTFIELD_POSITIONS), fill_value=False
    ).astype(int)


def load_position_dataset(data_dir: Path) -> PositionDataset:
    """Load outfield players with their attributes and listed positions.

    Keeps the first row of each duplicated ``ID`` in both source files, drops
    goalkeepers and parses attribute modifiers to base values.

    Args:
        data_dir: Folder with ``PlayerAttributeData.csv`` and ``CompleteDataset.csv``.

    Returns:
        The aligned features and multi-hot labels.

    Raises:
        ValueError: If a player lists no position, or an attribute value is missing
            or non-numeric.
    """
    attributes = (
        pd.read_csv(data_dir / ATTRIBUTES_FILE, low_memory=False)
        .drop_duplicates("ID")
        .set_index("ID")
        .drop(columns="Unnamed: 0", errors="ignore")
    )
    raw_positions = (
        pd.read_csv(data_dir / POSITIONS_FILE, low_memory=False)
        .drop_duplicates("ID")
        .set_index("ID")["Preferred Positions"]
    )
    if raw_positions.isna().any() or raw_positions.str.strip().eq("").any():
        msg = "A player lists no position"
        raise ValueError(msg)
    listed = raw_positions.str.split()
    goalkeeper_ids = listed.explode().loc[lambda s: s == GOALKEEPER].index
    outfield = listed.drop(goalkeeper_ids)

    labels = _multi_hot(outfield)
    features = attributes.loc[outfield.index].apply(_to_base_integer)
    return PositionDataset(features=features, labels=labels)
