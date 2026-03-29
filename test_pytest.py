# module 5 testing

from app import get_grade

def test_score_B():
    assert get_grade(85) == "B"
def test_score_C():
    assert get_grade(72) == "C"