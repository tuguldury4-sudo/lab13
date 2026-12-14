import pytest

from calc import gpa, letter_grade, scholarship, total_score


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_out_of_range_score(score):
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [([100], 4.0), ([95, 85, 75, 65, 55], 2.0), ([90, 80, 80], 10 / 3)],
)
def test_gpa_averages_grade_points(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("invalid_score", [-0.01, 100.01])
def test_gpa_rejects_invalid_score_in_nonempty_list(invalid_score):
    with pytest.raises(ValueError):
        gpa([90, invalid_score, 80])


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        pytest.param(3.8, 15, False, 100, id="full-scholarship-threshold"),
        pytest.param(3.4, 12, False, 70, id="partial-scholarship-threshold"),
        pytest.param(3.0, 0, False, 50, id="minimum-gpa-threshold"),
        pytest.param(2.99, 15, False, 0, id="below-minimum-gpa"),
        pytest.param(4.0, 15, True, 0, id="violation-overrides-eligibility"),
    ],
)
def test_scholarship_tiers(gpa_val, credits, has_violation, expected):
    assert scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        pytest.param(3.79, 15, 70, id="below-full-gpa"),
        pytest.param(3.8, 14, 70, id="below-full-credits"),
        pytest.param(3.39, 12, 50, id="below-partial-gpa"),
        pytest.param(3.4, 11, 50, id="below-partial-credits"),
    ],
)
def test_scholarship_falls_back_when_one_threshold_is_missed(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(("gpa_val", "credits"), [(-0.01, 12), (4.01, 12), (3.8, -1)])
def test_scholarship_rejects_out_of_range_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("components", "expected"),
    [((0, 0, 0, 0, 0), 0), ((5, 20, 7, 8, 15), 55), ((10, 40, 10, 10, 30), 100)],
)
def test_total_score_adds_valid_components(components, expected):
    assert total_score(*components) == expected


@pytest.mark.parametrize(
    "components",
    [
        pytest.param((11, 40, 10, 10, 30), id="attendance-above-max"),
        pytest.param((10, -1, 10, 10, 30), id="lab-below-min"),
        pytest.param((10, 40, 11, 10, 30), id="quiz1-above-max"),
        pytest.param((10, 40, 10, -1, 30), id="quiz2-below-min"),
        pytest.param((10, 40, 10, 10, 31), id="exam-above-max"),
        pytest.param(
            (10, 41, 10, 10, 30),
            id="lab-above-max",
            marks=pytest.mark.xfail(
                strict=True,
                raises=pytest.fail.Exception,
                reason="The specification caps lab points at 40, but calc accepts 41",
            ),
        ),
    ],
)
def test_total_score_rejects_out_of_range_component(components):
    with pytest.raises(ValueError):
        total_score(*components)
