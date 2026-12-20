import pytest

import calc


@pytest.mark.parametrize(
    "score,expected",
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
        (95, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 200])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    "scores,expected",
    [
        ([100], 4.0),
        ([0], 0.0),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 80], 3.5),
        ([60, 0, 100], pytest.approx(5.0 / 3.0)),
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == expected


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize("scores", [[-1], [101], [90, -0.1]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "gpa_val,credits,has_violation,expected",
    [
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (0.0, 0, False, 0),
        (4.0, 20, True, 0),
        (3.5, 15, True, 0),
        (3.1, 10, True, 0),
    ],
)
def test_scholarship_boundaries_and_rules(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val,credits,has_violation",
    [
        (-0.01, 12, False),
        (4.01, 12, False),
        (3.5, -1, False),
        (-1, -1, True),
    ],
)
def test_scholarship_invalid_inputs_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    "att,lab,quiz1,quiz2,exam,expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 10, 0, 20),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att,lab,quiz1,quiz2,exam",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 41, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="calc.py: lab > 50 үед л ValueError, спекээр 0-40")),
        pytest.param(5, 50, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="calc.py: lab > 50 үед л ValueError, спекээр 0-40")),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    "score,expected",
    [
        (59.999, "F"),
        (69.999, "D"),
        (79.999, "C"),
        (89.999, "B"),
    ],
)
def test_letter_grade_spec_upper_edges(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "gpa_val,credits,has_violation,expected",
    [
        (3.8, 12, False, 70),
        (3.4, 15, False, 70),
        (3.0, 12, False, 50),
        (3.0, 15, False, 50),
        (3.8, 0, False, 50),
        (3.4, 0, False, 50),
        (2.999, 15, False, 0),
        (3.399, 12, False, 50),
        (3.799, 15, False, 70),
    ],
)
def test_scholarship_spec_combinations(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val,credits,has_violation",
    [
        (3.5, -0.01, False),
        (4.0, -1, True),
        (-1, 15, False),
        (5.0, 15, False),
    ],
)
def test_scholarship_spec_error_paths(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    "att,lab,quiz1,quiz2,exam",
    [
        (10, 40, 10, 10, 30),
        (0, 0, 0, 0, 0),
        (10, 40, 0, 0, 0),
        (0, 0, 10, 10, 30),
    ],
)
def test_total_score_spec_bounds_and_range_oracle(att, lab, quiz1, quiz2, exam):
    total = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= total <= 100


@pytest.mark.parametrize(
    "att,lab,quiz1,quiz2,exam",
    [
        (-0.01, 20, 5, 5, 15),
        (10.01, 20, 5, 5, 15),
        (5, -0.01, 5, 5, 15),
        pytest.param(5, 40.01, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="calc.py: lab > 50 үед л ValueError, спекээр 0-40")),
        (5, 20, -0.01, 5, 15),
        (5, 20, 10.01, 5, 15),
        (5, 20, 5, -0.01, 15),
        (5, 20, 5, 10.01, 15),
        (5, 20, 5, 5, -0.01),
        (5, 20, 5, 5, 30.01),
    ],
)
def test_total_score_spec_error_paths(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)
