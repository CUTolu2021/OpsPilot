from eval_scoring import calculate_eval_score,passes_evaluation
import pytest

def test_valid_scores():
    scores = {
        "relevance": 1,
        "actionability": 2,
        "evidence_awareness": 2,
        "uncertainty": 2
    }
    assert calculate_eval_score(scores) == 7
def test_missing_criteria():
    scores = {
    "relevance": 0,
    "actionability": 2,
    "evidence_awareness": 2,
    "uncertaainty": 2
}
    with pytest.raises(ValueError):
        calculate_eval_score(scores)

def test_relevance():
    scores = {
        "relevance": 3,
        "actionability": 2,
        "evidence_awareness": 2,
        "uncertainty": 2
    }
    with pytest.raises(ValueError):
        calculate_eval_score(scores)

def test_relevance_bool():
    scores = {
        "relevance": True,
        "actionability": 2,
        "evidence_awareness": 2,
        "uncertainty": 2
    }
    with pytest.raises(ValueError):
        calculate_eval_score(scores)
    
def test_relevance_eval():
    scores = {
            "relevance": 0,
            "actionability": 2,
            "evidence_awareness": 2,
            "uncertainty": 2
        }
    assert passes_evaluation(scores) == False

def test_relevance_eval1():
    scores = {
                "relevance": 2,
                "actionability": 1,
                "evidence_awareness": 2,
                "uncertainty": 2
            }
    assert passes_evaluation(scores) == True