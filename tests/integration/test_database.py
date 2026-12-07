# Integration test with the SQLite database
import sqlite3

import pytest

from database import add_program, connect, get_programs
from tests.helpers import DATABASE, make_program


def test_database(tmp_path):
    # save and read back
    connection = connect(tmp_path / "test.db")
    add_program(connection, make_program())
    assert get_programs(connection) == [make_program()]

    # REQ-6: the database refuses bad data
    for bad in [dict(university=""), dict(degree="BS"), dict(tuition_in_state=-1),
                dict(acceptance_rate=1.5)]:
        with pytest.raises(sqlite3.IntegrityError):
            add_program(connection, make_program(**bad))
    connection.close()

    # the real database
    connection = connect(DATABASE)
    assert len(get_programs(connection)) == 159
    connection.close()
