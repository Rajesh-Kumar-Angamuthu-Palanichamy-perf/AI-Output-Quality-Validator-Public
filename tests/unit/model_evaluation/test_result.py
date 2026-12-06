import pytest

from aoqv.model_evaluation import ModelEvaluationResult


def test_model_evaluation_result_accepts_valid_values():
    result = ModelEvaluationResult(
        evaluator="LLMJudge",
        risk_level="LOW",
        score=0.95,
        reasoning="The response is well supported by the reference context.",
        findings=[],
        confidence=0.90,
    )

    assert result.evaluator == "LLMJudge"
    assert result.risk_level == "LOW"
    assert result.score == 0.95
    assert result.confidence == 0.90


def test_model_evaluation_result_rejects_invalid_risk_level():
    with pytest.raises(ValueError):
        ModelEvaluationResult(
            evaluator="LLMJudge",
            risk_level="UNKNOWN",
            score=0.5,
            reasoning="Test reasoning.",
        )


def test_model_evaluation_result_rejects_score_above_one():
    with pytest.raises(ValueError):
        ModelEvaluationResult(
            evaluator="LLMJudge",
            risk_level="MEDIUM",
            score=1.5,
            reasoning="Test reasoning.",
        )


def test_model_evaluation_result_rejects_negative_score():
    with pytest.raises(ValueError):
        ModelEvaluationResult(
            evaluator="LLMJudge",
            risk_level="MEDIUM",
            score=-0.1,
            reasoning="Test reasoning.",
        )


def test_model_evaluation_result_rejects_invalid_confidence():
    with pytest.raises(ValueError):
        ModelEvaluationResult(
            evaluator="LLMJudge",
            risk_level="MEDIUM",
            score=0.5,
            reasoning="Test reasoning.",
            confidence=1.5,
        )


def test_model_evaluation_result_rejects_empty_reasoning():
    with pytest.raises(ValueError):
        ModelEvaluationResult(
            evaluator="LLMJudge",
            risk_level="LOW",
            score=0.9,
            reasoning="",
        )


def test_model_evaluation_result_defaults_findings_and_confidence():
    result = ModelEvaluationResult(
        evaluator="LLMJudge",
        risk_level="HIGH",
        score=0.1,
        reasoning="The response contains unsupported claims.",
    )

    assert result.findings == []
    assert result.confidence == 0.0