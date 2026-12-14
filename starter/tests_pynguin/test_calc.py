#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.letter_grade(score=True)
    assert var_0 == "F"


def test_1():
    var_53 = ()
    var_60 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_53)
    assert var_60 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_60)


@pytest.mark.xfail(strict=True)
def test_2():
    calc_.gpa(scores={False, "\nO2)Q1Ii\x0c<=s)woQ", 74})


def test_3():
    var_53 = complex
    var_54 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_53)
    assert var_54 == 0


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x02\xfc\xe5T")


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-4308.28)


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"c\x94n\xb6m0\x1d\xdcX\xc7\xea\xf1-{\xdb\x9a\x87")


@pytest.mark.xfail(strict=True)
def test_7():
    var_54 = calc_.gpa(scores={False})
    assert var_54 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_58 = hash
    calc_.total_score(att=var_54, lab=var_54, quiz1=var_58, quiz2=-1573, exam=True)


def test_8():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-2502.53, credits=lambda *args, **kwargs: True, has_violation=str
        )


def test_9():
    var_55 = bool
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2534.51,
            lab=None,
            quiz1=var_55,
            quiz2=[],
            exam=b"g\xff\xbb\xedy\x07\xa4|\xdf\xe8<",
        )


def test_10():
    var_108 = 9.741104506918035
    var_109 = calc_.total_score(
        att=var_108, lab=3, quiz1=var_108, quiz2=var_108, exam=var_108
    )
    assert var_109 == pytest.approx(41.96441802767214, abs=0.01, rel=0.01)


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=659,
            lab=float,
            quiz1=b"\xd1\x05\x82R\xdc\x80\x15D\x06\x82\xa1`+R\x9f\x16",
            quiz2="{",
            exam=None,
        )


def test_12():
    var_0 = calc_.letter_grade(score=2)
    assert var_0 == "F"
    with pytest.raises(ValueError):
        calc_.gpa(scores=[66.72, 601.93])


def test_13():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=304.56, credits=1417.07, has_violation=complex(3589.0, -1969.972524)
        )


def test_14():
    var_55 = int
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=1981.06, quiz1=var_55, quiz2=calc_.gpa, exam=var_55
        )


def test_15():
    var_58 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=-234, quiz1=var_58, quiz2=(False, 1519, -925), exam=var_58
        )


def test_16():
    var_53 = ()
    var_60 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_53)
    assert var_60 == 0


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"T\xec;\xe4\xcc\x94aRn\xd2")


def test_18():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=True, credits=-3442.8, has_violation=complex(-1434.707, -644.0)
        )


def test_19():
    var_53 = (-119, 6472.93)
    var_96 = 20.818070172153163
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_96, quiz1=var_96, quiz2=var_96, exam=var_53
        )


def test_20():
    var_53 = 3.8
    var_95 = calc_.scholarship(gpa_val=var_53, credits=var_53, has_violation=set())
    assert var_95 == 50


def test_21():
    var_53 = -17.30534828263384
    var_103 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_53)
    assert var_103 == 0
    var_104 = calc_.scholarship(gpa_val=3.4, credits=1e-15, has_violation=var_103)
    assert var_104 == 50
    var_105 = 9.732992133427716
    with pytest.raises(ValueError):
        calc_.total_score(att=var_105, lab=3, quiz1=var_105, quiz2=var_105, exam=var_53)


def test_22():
    var_53 = 80.94538516532066
    var_95 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_53)
    assert var_95 == 0
    var_101 = 9.732992133427716
    with pytest.raises(ValueError):
        calc_.total_score(att=var_101, lab=3, quiz1=var_101, quiz2=var_101, exam=var_53)


def test_23():
    var_101 = 3.8
    with pytest.raises(ValueError):
        calc_.total_score(att=3, lab=var_101, quiz1=-1180, quiz2=var_101, exam=2567.13)


def test_24():
    var_101 = 3.95992417728816
    var_113 = calc_.scholarship(gpa_val=var_101, credits=2456.01, has_violation=())
    assert var_113 == 100


def test_25():
    var_101 = 9.741104506918035
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_101, lab=var_101, quiz1=var_101, quiz2=-1280.43, exam=[]
        )


def test_26():
    var_101 = 9.741104506918035
    with pytest.raises(ValueError):
        calc_.total_score(att=3.8, lab=var_101, quiz1=False, quiz2=842, exam=abs)
