"""Property-based tests derived from calc.py's module specification."""

import pytest
from hypothesis import example, given, strategies as st

import calc


VALID_SCORE = st.integers(min_value=0, max_value=100)
VALID_ATT = st.integers(min_value=0, max_value=10)
VALID_LAB = st.integers(min_value=0, max_value=40)
VALID_QUIZ = st.integers(min_value=0, max_value=10)
VALID_EXAM = st.integers(min_value=0, max_value=30)


@given(score=VALID_SCORE)
def test_letter_grade_is_always_in_valid_output_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(score=st.one_of(st.integers(max_value=-1), st.integers(min_value=101)))
def test_letter_grade_rejects_scores_outside_domain(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(scores=st.lists(VALID_SCORE, min_size=1, max_size=20))
def test_gpa_stays_in_zero_to_four_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(VALID_SCORE, min_size=1, max_size=20))
def test_gpa_is_invariant_under_reversing_scores(scores):
    assert calc.gpa(scores) == calc.gpa(list(reversed(scores)))


def test_gpa_rejects_empty_input():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(
    gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=200),
)
def test_violation_always_cancels_scholarship(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@given(
    gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=200),
    extra=st.integers(min_value=0, max_value=50),
)
def test_scholarship_is_monotone_in_credits_without_violation(gpa_val, credits, extra):
    before = calc.scholarship(gpa_val, credits, False)
    after = calc.scholarship(gpa_val, credits + extra, False)
    assert after >= before


@given(att=VALID_ATT, lab=VALID_LAB, quiz1=VALID_QUIZ, quiz2=VALID_QUIZ, exam=VALID_EXAM)
def test_total_score_equals_sum_and_stays_in_range(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == att + lab + quiz1 + quiz2 + exam
    assert 0 <= result <= 100


@given(att=VALID_ATT, lab=VALID_LAB, quiz1=VALID_QUIZ, quiz2=VALID_QUIZ, exam=VALID_EXAM)
def test_total_score_is_monotone_when_attendance_increases(att, lab, quiz1, quiz2, exam):
    increased = min(10, att + 1)
    assert calc.total_score(increased, lab, quiz1, quiz2, exam) >= calc.total_score(
        att, lab, quiz1, quiz2, exam
    )


@given(
    att=st.one_of(st.integers(max_value=-1), st.integers(min_value=11)),
    lab=VALID_LAB,
    quiz1=VALID_QUIZ,
    quiz2=VALID_QUIZ,
    exam=VALID_EXAM,
)
def test_total_score_rejects_invalid_attendance(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.xfail(
    strict=True,
    reason="calc.total_score accepts lab=41 although the specification caps lab at 40",
)
@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)
@given(
    att=VALID_ATT,
    lab=st.one_of(st.integers(max_value=-1), st.integers(min_value=41)),
    quiz1=VALID_QUIZ,
    quiz2=VALID_QUIZ,
    exam=VALID_EXAM,
)
def test_total_score_rejects_invalid_lab(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(
    att=VALID_ATT,
    lab=VALID_LAB,
    quiz1=st.one_of(st.integers(max_value=-1), st.integers(min_value=11)),
    quiz2=VALID_QUIZ,
    exam=VALID_EXAM,
)
def test_total_score_rejects_invalid_quiz1(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(
    att=VALID_ATT,
    lab=VALID_LAB,
    quiz1=VALID_QUIZ,
    quiz2=st.one_of(st.integers(max_value=-1), st.integers(min_value=11)),
    exam=VALID_EXAM,
)
def test_total_score_rejects_invalid_quiz2(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(
    att=VALID_ATT,
    lab=VALID_LAB,
    quiz1=VALID_QUIZ,
    quiz2=VALID_QUIZ,
    exam=st.one_of(st.integers(max_value=-1), st.integers(min_value=31)),
)
def test_total_score_rejects_invalid_exam(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(
    gpa_val=st.one_of(
        st.floats(max_value=-0.01, allow_nan=False, allow_infinity=False),
        st.floats(min_value=4.01, allow_nan=False, allow_infinity=False),
    ),
    credits=st.integers(min_value=0, max_value=200),
)
def test_scholarship_rejects_gpa_outside_domain(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@given(gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False), credits=st.integers(max_value=-1))
def test_scholarship_rejects_negative_credits(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)
