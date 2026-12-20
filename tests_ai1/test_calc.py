
import pytest
import calc


# ==================== letter_grade ====================

@pytest.mark.parametrize(
    "score, expected",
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
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_invalid_scores(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ==================== gpa ====================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([90], 4.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([59.99], 0.0),
        ([90, 80], 3.5),
        ([90, 80, 70, 60, 50], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
    ],
)
def test_gpa_calculation(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -0.01],
        [80, 100.01],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ==================== scholarship ====================

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (2.99, 15, False, 0),
        (0, 0, False, 0),
        (4.0, 30, True, 0),
        (3.8, 15, True, 0),
    ],
)
def test_scholarship_boundaries(
    gpa_val, credits, violation, expected
):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, violation",
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (-1, 0, False),
        (2.0, -1, False),
        (5.0, 20, False),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


# ==================== total_score ====================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (5, 20, 5, 5, 15, 50),
    ],
)
def test_total_score_calculation(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 50.01, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 10.01, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 10.01, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 30.01),
    ],
)
def test_total_score_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ==================== total_score: output range ====================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (10, 40, 10, 10, 30),
        (0, 0, 0, 0, 0),
        (5, 20, 5, 5, 15),
    ],
)
def test_total_score_always_within_range(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100
