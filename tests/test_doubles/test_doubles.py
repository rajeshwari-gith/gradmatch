# Test with a mocked database
from unittest.mock import patch

from tests.helpers import make_program, open_app, programs_table, search


def test_app_with_mocked_database():
    with patch("database.get_programs", return_value=[make_program(university="Mock University")]):
        at = search(open_app())
    assert list(programs_table(at)["University"]) == ["Mock University"]
