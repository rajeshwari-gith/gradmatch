# Acceptance test for the user story
from tests.helpers import open_app, programs_table, search


def test_student_finds_ms_programs_they_can_afford():
    programs = programs_table(search(open_app(), budget=35000))
    costs = list(programs["Yearly cost"])
    assert costs == sorted(costs) and max(costs) <= 35000

