import pytest

from applied_ml.__main__ import main
from applied_ml.hello import ASSIGNMENT_TITLES, build_greeting


@pytest.mark.parametrize("assignment_id", list(ASSIGNMENT_TITLES))
def test_build_greeting_names_assignment_when_id_is_known(assignment_id):
    assert assignment_id in build_greeting(assignment_id)


def test_build_greeting_raises_when_id_is_unknown():
    with pytest.raises(ValueError, match="Unknown assignment"):
        build_greeting("INL9")


def test_main_prints_one_greeting_per_assignment(capsys):
    main()

    assert len(capsys.readouterr().out.splitlines()) == len(ASSIGNMENT_TITLES)
