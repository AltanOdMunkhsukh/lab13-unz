"""Лаб 13, Хэсэг B: calc.py-гийн шинж чанарт суурилсан (Hypothesis) тестүүд."""
import pytest
from hypothesis import example, given, strategies as st

import calc

GRADES = {"A", "B", "C", "D", "F"}
RANK = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)

# total_score: талбар бүрийн спекийн муж
LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}


def valid_parts():
    """Таван талбарыг бүгдийг спекийн мужид нь үүсгэнэ."""
    return st.fixed_dictionaries(
        {name: st.integers(min_value=0, max_value=hi) for name, hi in LIMITS.items()}
    )


def out_of_range(hi):
    """Мужаас гадуур утга: доод талд (<0) ЭСВЭЛ дээд талд (>hi)."""
    return st.one_of(
        st.integers(min_value=-1000, max_value=-1),
        st.integers(min_value=hi + 1, max_value=hi + 1000),
    )


# 1. Гаралтын олонлог
@given(score=valid_score)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADES


# 2. Монотон: оноо өсөхөд үнэлгээ буурахгүй
@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):
    lo, hi = min(a, b), max(a, b)
    assert RANK[calc.letter_grade(lo)] <= RANK[calc.letter_grade(hi)]


# 3. Алдааны гэрээ: 0-100-аас гадуур бол ValueError
@given(score=st.one_of(st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
                       st.floats(min_value=100.001, allow_nan=False, allow_infinity=False)))
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 4. Муж/инвариант: голч 0..4
@given(scores=st.lists(valid_score, min_size=1, max_size=30))
def test_gpa_between_0_and_4(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 5. Метаморф: жагсаалтыг эргүүлэх, давхардуулахад голч өөрчлөгдөхгүй
@given(scores=st.lists(valid_score, min_size=1, max_size=30))
def test_gpa_metamorphic(scores):
    g = calc.gpa(scores)
    assert calc.gpa(list(reversed(scores))) == pytest.approx(g)
    assert calc.gpa(scores + scores) == pytest.approx(g)


# 5b. Алдааны гэрээ: хоосон жагсаалт -> ValueError
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# 6. Гаралтын олонлог + зөрчилтэй бол 0
@given(g=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(min_value=0, max_value=40),
       violation=st.booleans())
def test_scholarship_output_set(g, credits, violation):
    result = calc.scholarship(g, credits, violation)
    assert result in {0, 50, 70, 100}
    if violation:
        assert result == 0


# 7. Монотон: голч өсөхөд тэтгэлэг буурахгүй
@given(a=st.floats(min_value=0, max_value=4, allow_nan=False),
       b=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(min_value=0, max_value=40))
def test_scholarship_monotonic_in_gpa(a, b, credits):
    lo, hi = min(a, b), max(a, b)
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


# 7b. Алдааны гэрээ: gpa 0-4-өөс гадуур эсвэл credits < 0 -> ValueError
@given(g=st.one_of(st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
                   st.floats(min_value=4.001, allow_nan=False, allow_infinity=False)),
       credits=st.integers(min_value=0, max_value=40))
def test_scholarship_rejects_bad_gpa(g, credits):
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, False)


@given(g=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(max_value=-1))
def test_scholarship_rejects_negative_credits(g, credits):
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, False)


# 8. Муж/инвариант: хүчинтэй оролтод нийт оноо 0..100
@given(parts=valid_parts())
def test_total_score_between_0_and_100(parts):
    assert 0 <= calc.total_score(**parts) <= 100


# 9. Алдааны гэрээ ТАЛБАР БҮРД: нэг талбар мужаас гадуур, бусад нь мужид -> ValueError
def check_rejects(field, bad, parts):
    parts = dict(parts, **{field: bad})
    with pytest.raises(ValueError):
        calc.total_score(**parts)


@given(bad=out_of_range(LIMITS["att"]), parts=valid_parts())
def test_total_score_rejects_bad_att(bad, parts):
    check_rejects("att", bad, parts)


@pytest.mark.xfail(strict=True, reason="calc.py: lab > 50 үед л ValueError, спекээр > 40 байх ёстой")
@given(bad=out_of_range(LIMITS["lab"]), parts=valid_parts())
@example(bad=41, parts={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0})
def test_total_score_rejects_bad_lab(bad, parts):
    check_rejects("lab", bad, parts)


@given(bad=out_of_range(LIMITS["quiz1"]), parts=valid_parts())
def test_total_score_rejects_bad_quiz1(bad, parts):
    check_rejects("quiz1", bad, parts)


@given(bad=out_of_range(LIMITS["quiz2"]), parts=valid_parts())
def test_total_score_rejects_bad_quiz2(bad, parts):
    check_rejects("quiz2", bad, parts)


@given(bad=out_of_range(LIMITS["exam"]), parts=valid_parts())
def test_total_score_rejects_bad_exam(bad, parts):
    check_rejects("exam", bad, parts)
