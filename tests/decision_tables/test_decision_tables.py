# Decision table test for admission chance
from programs import chance


def test_decision_table():
    # REQ-4: table C in TEST_PLAN.md (acceptance rate, GPA -> chance)
    table_c = [(0.05, 4.0, "Reach"), (0.15, 3.8, "Match"), (0.15, 3.5, "Reach"), (0.40, 3.8, "Safety"),
               (0.40, 3.5, "Match"), (0.40, 2.5, "Reach"), (0.80, 3.5, "Safety"), (0.80, 2.5, "Match")]
    for rate, gpa, expected in table_c:
        assert chance(gpa, rate) == expected
