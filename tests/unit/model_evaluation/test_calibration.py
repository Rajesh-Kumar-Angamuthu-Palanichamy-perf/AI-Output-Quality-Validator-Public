import pytest

from aoqv.model_evaluation.calibration import (
    CalibrationDecision,
    JudgeCalibrationPolicy,
)
from aoqv.model_evaluation.result import ModelEvaluationResult


def test_calibration_decision_accepts_valid_values():
    decision = CalibrationDecision(
        accepted=True,
        requires_review=False,
        reason="Evaluation passed calibration.",
    )

    assert decision.accepted is True
    assert decision.requires_review is False


def test_calibration_decision_rejects_non_boolean_accepted():
    with pytest.raises(TypeError):
        CalibrationDecision(
            accepted="yes",
            requires_review=False,
            reason="Evaluation passed calibration.",
        )


def test_calibration_decision_rejects_non_boolean_review():
    with pytest.raises(TypeError):
        CalibrationDecision(
            accepted=True,
            requires_review="no",
            reason="Evaluation passed calibration.",
        )


def test_calibration_decision_requires_reason():
    with pytest.raises(ValueError):
        CalibrationDecision(
            accepted=True,
            requires_review=False,
            reason="",
        )


def test_low_confidence_requires_review():
    policy = JudgeCalibrationPolicy()

    decision = policy.evaluate(
        model_risk="LOW",
        model_confidence=0.79,
        deterministic_risk="LOW",
    )

    assert decision.accepted is False
    assert decision.requires_review is True


def test_disagreement_requires_review():
    policy = JudgeCalibrationPolicy()

    decision = policy.evaluate(
        model_risk="HIGH",
        model_confidence=0.95,
        deterministic_risk="MEDIUM",
    )

    assert decision.accepted is False
    assert decision.requires_review is True


def test_agreement_with_high_confidence_is_accepted():
    policy = JudgeCalibrationPolicy()

    decision = policy.evaluate(
        model_risk="HIGH",
        model_confidence=0.95,
        deterministic_risk="HIGH",
    )

    assert decision.accepted is True
    assert decision.requires_review is False


def test_model_risk_must_be_valid():
    policy = JudgeCalibrationPolicy()

    with pytest.raises(ValueError):
        policy.evaluate(
            model_risk="UNKNOWN",
            model_confidence=0.95,
            deterministic_risk="HIGH",
        )


def test_deterministic_risk_must_be_valid():
    policy = JudgeCalibrationPolicy()

    with pytest.raises(ValueError):
        policy.evaluate(
            model_risk="HIGH",
            model_confidence=0.95,
            deterministic_risk="UNKNOWN",
        )


def test_confidence_must_be_between_zero_and_one():
    policy = JudgeCalibrationPolicy()

    with pytest.raises(ValueError):
        policy.evaluate(
            model_risk="HIGH",
            model_confidence=1.1,
            deterministic_risk="HIGH",
        )

def test_policy_loads_configured_minimum_confidence():
    policy = JudgeCalibrationPolicy()

    assert policy.minimum_confidence == 0.80


def test_policy_loads_deterministic_agreement_requirement():
    policy = JudgeCalibrationPolicy()

    assert policy.require_deterministic_agreement is True


def test_policy_loads_disagreement_review_requirement():
    policy = JudgeCalibrationPolicy()

    assert policy.require_review_on_disagreement is True

def test_custom_confidence_threshold_can_be_configured(tmp_path):
    config_file = tmp_path / "model_evaluation.yaml"

    config_file.write_text(
        """
model_evaluation:
  calibration:
    minimum_confidence: 0.90
    require_deterministic_agreement: true
    require_review_on_disagreement: true
""".strip(),
        encoding="utf-8",
    )

    policy = JudgeCalibrationPolicy(
        config_path=str(config_file)
    )

    decision = policy.evaluate(
        model_risk="LOW",
        model_confidence=0.85,
        deterministic_risk="LOW",
    )

    assert decision.accepted is False
    assert decision.requires_review is True


def test_disagreement_requirement_can_be_disabled(tmp_path):
    config_file = tmp_path / "model_evaluation.yaml"

    config_file.write_text(
        """
model_evaluation:
  calibration:
    minimum_confidence: 0.80
    require_deterministic_agreement: false
    require_review_on_disagreement: true
""".strip(),
        encoding="utf-8",
    )

    policy = JudgeCalibrationPolicy(
        config_path=str(config_file)
    )

    decision = policy.evaluate(
        model_risk="HIGH",
        model_confidence=0.95,
        deterministic_risk="MEDIUM",
    )

    assert decision.accepted is True
    assert decision.requires_review is False


def test_disagreement_review_can_be_disabled(tmp_path):
    config_file = tmp_path / "model_evaluation.yaml"

    config_file.write_text(
        """
model_evaluation:
  calibration:
    minimum_confidence: 0.80
    require_deterministic_agreement: true
    require_review_on_disagreement: false
""".strip(),
        encoding="utf-8",
    )

    policy = JudgeCalibrationPolicy(
        config_path=str(config_file)
    )

    decision = policy.evaluate(
        model_risk="HIGH",
        model_confidence=0.95,
        deterministic_risk="MEDIUM",
    )

    assert decision.accepted is False
    assert decision.requires_review is False

def test_confidence_exactly_at_threshold_is_accepted():
    policy = JudgeCalibrationPolicy()

    decision = policy.evaluate(
        model_risk="LOW",
        model_confidence=0.80,
        deterministic_risk="LOW",
    )

    assert decision.accepted is True
    assert decision.requires_review is False


def test_confidence_just_below_threshold_requires_review():
    policy = JudgeCalibrationPolicy()

    decision = policy.evaluate(
        model_risk="LOW",
        model_confidence=0.7999,
        deterministic_risk="LOW",
    )

    assert decision.accepted is False
    assert decision.requires_review is True


def test_zero_confidence_requires_review():
    policy = JudgeCalibrationPolicy()

    decision = policy.evaluate(
        model_risk="LOW",
        model_confidence=0.0,
        deterministic_risk="LOW",
    )

    assert decision.accepted is False
    assert decision.requires_review is True


def test_full_confidence_with_agreement_is_accepted():
    policy = JudgeCalibrationPolicy()

    decision = policy.evaluate(
        model_risk="HIGH",
        model_confidence=1.0,
        deterministic_risk="HIGH",
    )

    assert decision.accepted is True
    assert decision.requires_review is False

def test_calibration_classes_are_available_from_package():
    from aoqv.model_evaluation import (
        CalibrationDecision,
        JudgeCalibrationPolicy,
    )

    assert CalibrationDecision is not None
    assert JudgeCalibrationPolicy is not None

def test_calibration_works_with_model_evaluation_result():
    result = ModelEvaluationResult(
        evaluator="LLMJudge",
        risk_level="HIGH",
        score=0.90,
        reasoning="The response contains an unsupported factual claim.",
        findings=["Unsupported claim detected."],
        confidence=0.95,
    )

    policy = JudgeCalibrationPolicy()

    decision = policy.evaluate(
        model_risk=result.risk_level,
        model_confidence=result.confidence,
        deterministic_risk="HIGH",
    )

    assert decision.accepted is True
    assert decision.requires_review is False


def test_calibration_requires_review_for_disagreement_with_result():
    result = ModelEvaluationResult(
        evaluator="LLMJudge",
        risk_level="MEDIUM",
        score=0.60,
        reasoning="The response contains a potentially unsupported claim.",
        findings=["Potentially unsupported claim."],
        confidence=0.95,
    )

    policy = JudgeCalibrationPolicy()

    decision = policy.evaluate(
        model_risk=result.risk_level,
        model_confidence=result.confidence,
        deterministic_risk="HIGH",
    )

    assert decision.accepted is False
    assert decision.requires_review is True