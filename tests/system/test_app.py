# System test of the whole app
from tests.helpers import open_app, programs_table, search


def test_whole_app():
    at = open_app()
    assert at.title[0].value == "GradMatch"
    search(at, home_state="OH", budget=100000)
    assert list(programs_table(at).columns) == ["University", "State", "Yearly cost", "Chance", "Website"]

    search(at, field="Mechanical Engineering", budget=1000)
    assert at.info[0].value == "No programs fit your budget. Try a bigger budget."
