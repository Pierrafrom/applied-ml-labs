import pandas as pd
import pytest

from applied_ml.inl1.data import OUTFIELD_POSITIONS, load_position_dataset


def write_csvs(tmp_path, attributes, positions):
    pd.DataFrame(attributes).to_csv(tmp_path / "PlayerAttributeData.csv")
    pd.DataFrame(positions).to_csv(tmp_path / "CompleteDataset.csv")


@pytest.fixture
def raw_players(tmp_path):
    attributes = {
        "ID": [1, 2, 2, 3, 4],
        "Dribbling": ["81+1", 60, 99, "66-5", 70],
        "Strength": [70, 71, 72, 73, 74],
    }
    positions = {
        "ID": [1, 2, 2, 3, 4],
        "Preferred Positions": ["ST LW ", "CB ", "CM ", "GK ", "CM CDM "],
    }
    write_csvs(tmp_path, attributes, positions)
    return tmp_path


def test_load_keeps_first_duplicate_and_drops_goalkeepers(raw_players):
    dataset = load_position_dataset(raw_players)

    assert list(dataset.features.index) == [1, 2, 4]
    assert dataset.features.loc[2, "Dribbling"] == 60


def test_load_parses_modifier_cells_to_base_value(raw_players):
    assert load_position_dataset(raw_players).features.loc[1, "Dribbling"] == 81


def test_load_returns_multi_hot_labels_over_all_outfield_positions(raw_players):
    labels = load_position_dataset(raw_players).labels

    assert list(labels.columns) == list(OUTFIELD_POSITIONS)
    assert labels.loc[1, ["ST", "LW"]].tolist() == [1, 1]
    assert labels.loc[1].sum() == 2


def test_load_features_contain_only_attribute_columns(raw_players):
    assert list(load_position_dataset(raw_players).features.columns) == [
        "Dribbling",
        "Strength",
    ]


def test_load_raises_when_attribute_is_not_numeric(tmp_path):
    write_csvs(
        tmp_path,
        {"ID": [1], "Dribbling": ["abc"]},
        {"ID": [1], "Preferred Positions": ["ST "]},
    )

    with pytest.raises(ValueError, match="Dribbling"):
        load_position_dataset(tmp_path)


def test_load_raises_when_a_position_is_unknown(tmp_path):
    write_csvs(
        tmp_path,
        {"ID": [1], "Dribbling": [70]},
        {"ID": [1], "Preferred Positions": ["XYZ "]},
    )

    with pytest.raises(ValueError, match="XYZ"):
        load_position_dataset(tmp_path)


def test_load_raises_when_a_player_lists_no_position(tmp_path):
    write_csvs(
        tmp_path,
        {"ID": [1, 2], "Dribbling": [70, 71]},
        {"ID": [1, 2], "Preferred Positions": ["ST ", None]},
    )

    with pytest.raises(ValueError, match="no position"):
        load_position_dataset(tmp_path)
