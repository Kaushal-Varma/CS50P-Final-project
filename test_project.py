from project import decide_bunk
from project import decide_go_out
from project import decide_all_nighter
from project import decide_study_or_rest

def test_decide_bunk():
    assert decide_bunk(70, "Yes", 4)[0] == "NO"
    assert decide_bunk(90, "No", 1)[0] == "YES"
    assert decide_bunk(80, "No", 2)[0] == "RISKY"


def test_decide_go_out():
    assert decide_go_out(5, "Yes", "Low")[0] == "NO"
    assert decide_go_out(1, "No", "High")[0] == "YES"
    assert decide_go_out(2, "No", "Medium")[0] == "RISKY"

def test_decide_study_or_rest():
    assert decide_study_or_rest(4, "Low", "No")[0] == "REST"
    assert decide_study_or_rest(7, "Medium", "Yes")[0] == "STUDY"
    assert decide_study_or_rest(7, "High", "No")[0] == "BALANCED"

def test_decide_all_nighter():
    assert decide_all_nighter("No", 20, "High")[0] == "NO"
    assert decide_all_nighter("Yes", 80, "Medium")[0] == "MAYBE"
    assert decide_all_nighter("Yes", 40, "High")[0] == "NO"
