import pytest

from calc import gpa, letter_grade, scholarship, total_score


@pytest.mark.parametrize(
    ("score", "expected"),
    [(0, "F"), (59.99, "F"), (60, "D"), (69.99, "D"),
     (70, "C"), (79.99, "C"), (80, "B"), (89.99, "B"),
     (90, "A"), (100, "A")],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_outside_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [([95], 4), ([50], 0), ([90, 80, 70, 60, 50], 2)],
)
def test_gpa(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], [80, -1], [101]])
def test_gpa_invalid(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [(4, 15, False, 100), (3.8, 15, False, 100),
     (3.8, 14, False, 70), (3.4, 12, False, 70),
     (3.4, 11, False, 50), (3.0, 0, False, 50),
     (2.99, 20, False, 0), (0, 0, False, 0),
     (4, 20, True, 0)],
)
def test_scholarship_tiers(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation"),
    [(-0.01, 12, False), (4.01, 12, False), (3.8, -1, False),
     (4.01, 12, True)],
)
def test_scholarship_invalid(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, violation)


@pytest.mark.parametrize(
    ("components", "expected"),
    [((0, 0, 0, 0, 0), 0), ((10, 40, 10, 10, 30), 100),
     ((5, 20, 5, 6, 15), 51)],
)
def test_total_score(components, expected):
    assert total_score(*components) == expected


@pytest.mark.parametrize(
    "components",
    [(-1, 0, 0, 0, 0), (11, 0, 0, 0, 0),
     (0, -1, 0, 0, 0),
     pytest.param((0, 41, 0, 0, 0), marks=pytest.mark.xfail(
         strict=True, reason="implementation accepts lab scores above the specified maximum of 40")),
     (0, 0, -1, 0, 0), (0, 0, 11, 0, 0),
     (0, 0, 0, -1, 0), (0, 0, 0, 11, 0),
     (0, 0, 0, 0, -1), (0, 0, 0, 0, 31)],
)
def test_total_score_invalid(components):
    with pytest.raises(ValueError):
        total_score(*components)


def test_gpa_is_invariant_under_reordering_and_duplication():
    scores = [91, 72, 55, 81]
    assert gpa(list(reversed(scores))) == pytest.approx(gpa(scores))
    assert gpa(scores * 2) == pytest.approx(gpa(scores))


def test_scholarship_does_not_decrease_with_gpa_or_credits():
    gpas = [2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0]
    credits = [0, 11, 12, 14, 15, 20]
    for credit in credits:
        awards = [scholarship(value, credit, False) for value in gpas]
        assert awards == sorted(awards)
    for value in gpas:
        awards = [scholarship(value, credit, False) for credit in credits]
        assert awards == sorted(awards)


@pytest.mark.parametrize("index", range(5))
def test_total_score_tracks_each_component(index):
    baseline = [3, 12, 4, 5, 10]
    increased = baseline.copy()
    increased[index] += 1
    assert total_score(*baseline) == 34
    assert total_score(*increased) == 35
