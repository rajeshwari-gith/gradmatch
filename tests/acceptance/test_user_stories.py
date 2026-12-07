# Acceptance tests for the user stories
from tests.helpers import open_app, programs_table, search


def test_story_1_student_finds_ms_programs_they_can_afford():
    programs = programs_table(search(open_app(), budget=35000))
    costs = list(programs["Yearly cost"])
    assert len(costs) > 0
    assert costs == sorted(costs) and max(costs) <= 35000
    assert set(programs["Chance"]) <= {"Safety", "Match", "Reach"}


def test_story_2_student_finds_phd_programs():
    programs = programs_table(search(open_app(), degree="PhD", budget=100000))
    assert len(programs) == 8
    assert set(programs["Chance"]) <= {"Safety", "Match", "Reach"}
