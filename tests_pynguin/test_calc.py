#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.letter_grade(score=False)
    assert var_0 == "F"


def test_1():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    var_40 = calc_.total_score(
        att=var_16, lab=var_16, quiz1=var_16, quiz2=var_16, exam=True
    )
    assert var_40 == 1
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_16)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"d\x01\xde\xf0\xa7w\x85\xed\x84\xd3\xb4\xbf\x8a")


def test_3():
    var_16 = calc_.scholarship(gpa_val=False, credits=0, has_violation=False)
    assert var_16 == 0
    var_18 = calc_.total_score(
        att=var_16, lab=var_16, quiz1=var_16, quiz2=var_16, exam=var_16
    )
    assert var_18 == 0


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"us\x9e\x92%\xb2\x14\tO\x82")


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-842.23)


def test_6():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-20.81,
            lab=1,
            quiz1=var_16,
            quiz2=(var_16, 1300.76, var_16),
            exam=1815.53,
        )


def test_7():
    var_16 = calc_.scholarship(gpa_val=False, credits=0, has_violation=False)
    assert var_16 == 0


def test_8():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=881,
            credits={3267.76, 40.91, -842.23},
            has_violation=b"\x17<B\xa5\n\x1e.(w",
        )


def test_9():
    var_0 = calc_.letter_grade(score=70)
    assert var_0 == "C"


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=-1105, has_violation=-103.81)


def test_11():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    var_46 = calc_.total_score(
        att=var_16, lab=var_16, quiz1=var_16, quiz2=var_16, exam=var_16
    )
    assert var_46 == 0
    var_47 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-24, credits=-19.98, has_violation=var_47)


def test_12():
    var_16 = calc_.scholarship(gpa_val=3.8, credits=2082, has_violation=set())
    assert var_16 == 100
    with pytest.raises(ValueError):
        calc_.total_score(att=12, lab=var_16, quiz1=True, quiz2=1404, exam={})


def test_13():
    var_16 = calc_.scholarship(gpa_val=False, credits=0, has_violation=False)
    assert var_16 == 0
    var_19 = calc_.scholarship(
        gpa_val=var_16, credits=var_16, has_violation=(-2129.32, "qO}\x0c/Y\rPrS#}m0")
    )
    assert var_19 == 0


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"C\xdd\xc5\x8a")


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x12)R\xc8~\xdb\xf2\xfe\xea")


def test_16():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_16,
            lab=var_16,
            quiz1=-976,
            quiz2=b"\xbb%\xe2\xf7\xc9\x92\xa3\x9a\xb7I\x15\xa9\xe0K\xf5S\x8c\xac\xb1",
            exam=var_16,
        )


def test_17():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    var_28 = calc_.gpa(scores=[3.4])
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_18():
    var_37 = float
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=63,
            quiz1=var_37,
            quiz2=var_37,
            exam=complex(-317.79, 1543.0143885),
        )


def test_19():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    var_40 = calc_.total_score(
        att=var_16, lab=var_16, quiz1=3.8, quiz2=var_16, exam=var_16
    )
    assert var_40 == pytest.approx(3.8, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=var_40, credits=var_16, has_violation=())
    assert var_46 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_16, lab=var_16, quiz1=var_46, quiz2=var_46, exam=var_40
        )


def test_20():
    var_16 = calc_.scholarship(gpa_val=False, credits=0, has_violation=False)
    assert var_16 == 0
    var_18 = calc_.total_score(
        att=var_16, lab=var_16, quiz1=var_16, quiz2=var_16, exam=var_16
    )
    assert var_18 == 0
    var_19 = lambda *args, **kwargs: True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_16, lab=-720.75, quiz1=var_19, quiz2=var_19, exam=-799.9
        )


def test_21():
    var_16 = calc_.scholarship(gpa_val=3.8, credits=2082, has_violation=set())
    assert var_16 == 100


def test_22():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_16, quiz1=var_16, quiz2=118.62, exam=True)


def test_23():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_16, lab=var_16, quiz1=var_16, quiz2=-2942.23, exam=var_16
        )


def test_24():
    var_16 = calc_.scholarship(gpa_val=3.0, credits=True, has_violation=False)
    assert var_16 == 50


def test_25():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    var_40 = calc_.total_score(
        att=var_16, lab=var_16, quiz1=3.8, quiz2=var_16, exam=var_16
    )
    assert var_40 == pytest.approx(3.8, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=var_40, credits=var_16, has_violation=())
    assert var_46 == 50


def test_26():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    var_40 = calc_.total_score(
        att=var_16, lab=var_16, quiz1=3.8, quiz2=var_16, exam=var_16
    )
    assert var_40 == pytest.approx(3.8, abs=0.01, rel=0.01)
    var_57 = calc_.total_score(
        att=False, lab=var_40, quiz1=var_16, quiz2=var_16, exam=var_40
    )
    assert var_57 == pytest.approx(7.6, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_40, lab=False, quiz1=var_16, quiz2=var_16, exam=-1)


def test_27():
    var_16 = calc_.scholarship(gpa_val=True, credits=67, has_violation=())
    assert var_16 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_16, lab=var_16, quiz1=var_16, quiz2=True, exam=1450)
