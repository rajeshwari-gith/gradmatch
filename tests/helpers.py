# Made-up programs and students, and app helpers for the tests
from pathlib import Path

from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]
APP = str(ROOT / "app.py")
DATABASE = ROOT / "data" / "gradmatch.db"


def make_program(**changes):
    values = dict(university="Test University", degree="MS", field="Computer Science", state="MI",
                  tuition_in_state=10000, tuition_out_state=20000, living_cost=15000,
                  acceptance_rate=0.5, website="https://example.edu")
    values.update(changes)
    return values


def make_student(**changes):
    values = dict(degree="MS", field="Computer Science", gpa=3.5, home_state="MI", budget=40000)
    values.update(changes)
    return values


def open_app():
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert not at.exception
    return at


def search(at, degree="MS", field="Computer Science", gpa=3.5, home_state="MI", budget=40000):
    at.radio(key="degree").set_value(degree)
    at.selectbox(key="field").set_value(field)
    at.number_input(key="gpa").set_value(gpa)
    at.selectbox(key="home_state").set_value(home_state)
    at.number_input(key="budget").set_value(budget)
    at.button[0].click().run()
    assert not at.exception
    return at


def programs_table(at):
    return at.dataframe[0].value
