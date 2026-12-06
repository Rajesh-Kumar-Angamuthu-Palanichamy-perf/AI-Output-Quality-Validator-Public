import pytest

from aoqv.model_evaluation import JudgeScore, JudgeScoreInterpreter


def test_judge_score_accepts_valid_values():
    result = JudgeScore(
        score=0.85,
        confidence=0.90,
        risk_level="LOW",
    )

    assert result.score == 0.85
    assert result.confidence == 0.90
    assert result.risk_level == "LOW"


def test_judge_score_rejects_invalid_score():
    with pytest.raises(ValueError):
        JudgeScore(
            score=1.5,
            confidence=0.90,
            risk_level="LOW",
        )


def test_judge_score_rejects_invalid_confidence():
    with pytest.raises(ValueError):
        JudgeScore(
            score=0.85,
            confidence=-0.1,
            risk_level="LOW",
        )


def test_judge_score_rejects_invalid_risk():
    with pytest.raises(ValueError):
        JudgeScore(
            score=0.85,
            confidence=0.90,
            risk_level="UNKNOWN",
        )


def test_interpreter_normalizes_risk_level():
    interpreter = JudgeScoreInterpreter()

    result = interpreter.interpret(
        score=0.70,
        confidence=0.75,
        risk_level="medium",
    )

    assert result.risk_level == "MEDIUM"
    assert result.score == 0.70
    assert result.confidence == 0.75


def test_high_confidence():
    interpreter = JudgeScoreInterpreter()

    assert interpreter.confidence_level(0.80) == "HIGH"
    assert interpreter.confidence_level(0.95) == "HIGH"


def test_medium_confidence():
    interpreter = JudgeScoreInterpreter()

    assert interpreter.confidence_level(0.60) == "MEDIUM"
    assert interpreter.confidence_level(0.79) == "MEDIUM"


def test_low_confidence():
    interpreter = JudgeScoreInterpreter()

    assert interpreter.confidence_level(0.59) == "LOW"
    assert interpreter.confidence_level(0.20) == "LOW"


def test_confidence_level_rejects_invalid_value():
    interpreter = JudgeScoreInterpreter()

    with pytest.raises(ValueError):
        interpreter.confidence_level(1.1)