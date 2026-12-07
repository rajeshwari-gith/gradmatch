# Test with a mocked database
from unittest.mock import Mock, patch

from tests.helpers import make_program, open_app, programs_table, search


def test_app_with_mocked_database():
    fake_programs = Mock(return_value=[make_program(university="Mock University")])
    with patch("database.get_programs", fake_programs):
        at = search(open_app())
    fake_programs.assert_called()
    assert list(programs_table(at)["University"]) == ["Mock University"]
