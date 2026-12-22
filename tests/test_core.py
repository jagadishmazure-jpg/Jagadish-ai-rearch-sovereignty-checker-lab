import pytest
from ai_rearch_sovereignty_checker_lab.core import Signal, evaluate, gate

@pytest.mark.parametrize("score,expected", [(100,"READY"),(90,"READY"),(70,"READY"),(69,"NOT READY"),(50,"NOT READY"),(0,"NOT READY")])
def test_single(score,expected):
    assert evaluate([Signal("x",score)])["verdict"]==expected

@pytest.mark.parametrize("scores", [(90,80),(80,80),(100,40),(75,65),(85,55)])
def test_ready_pairs(scores):
    assert gate([Signal("a",scores[0]),Signal("b",scores[1])])

@pytest.mark.parametrize("scores", [(15,99),(39,100),(0,100),(30,90),(20,80)])
def test_weakest_link_blocks(scores):
    assert not gate([Signal("a",scores[0],3),Signal("b",scores[1])])

def test_empty_rejected():
    with pytest.raises(ValueError): evaluate([])
def test_bad_score_rejected():
    with pytest.raises(ValueError): evaluate([Signal("x",101)])
def test_bad_weight_rejected():
    with pytest.raises(ValueError): evaluate([Signal("x",50,0)])
def test_weakest_named():
    assert evaluate([Signal("gov",50),Signal("cost",90)])["weakest"]=="gov"
def test_weighted_math():
    assert evaluate([Signal("a",100,1),Signal("b",0,1)])["score"]==50.0
