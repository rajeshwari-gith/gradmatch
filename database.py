# SQLite database for programs
import sqlite3

# The CHECK rules make SQLite refuse bad values (REQ-6)
SCHEMA = """
-- programs: no empty names, only MS or PhD, 2-letter state, no negative costs,
-- acceptance rate from 0 to 1
CREATE TABLE IF NOT EXISTS programs (
    university        TEXT    NOT NULL CHECK (university != ''),
    degree            TEXT    NOT NULL CHECK (degree IN ('MS', 'PhD')),
    field             TEXT    NOT NULL CHECK (field != ''),
    state             TEXT    NOT NULL CHECK (length(state) = 2),
    tuition_in_state  INTEGER NOT NULL CHECK (tuition_in_state >= 0),
    tuition_out_state INTEGER NOT NULL CHECK (tuition_out_state >= 0),
    living_cost       INTEGER NOT NULL CHECK (living_cost >= 0),
    acceptance_rate   REAL    NOT NULL CHECK (acceptance_rate BETWEEN 0 AND 1),
    website           TEXT    NOT NULL
);
"""


def connect(path):
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row  # rows can be read by column name
    connection.executescript(SCHEMA)
    return connection


def add_program(connection, program):
    connection.execute(
        "INSERT INTO programs VALUES (:university, :degree, :field, :state, :tuition_in_state, "
        ":tuition_out_state, :living_cost, :acceptance_rate, :website)", program)
    connection.commit()


def get_programs(connection):
    rows = connection.execute("SELECT * FROM programs ORDER BY university")
    return [dict(row) for row in rows]

