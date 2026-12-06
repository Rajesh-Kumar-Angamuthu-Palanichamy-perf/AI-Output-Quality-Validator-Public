import pytest

from aoqv.model_evaluation import (
    EvaluatorAgreement,
    EvaluatorAgreementCalculator,
)


def test_agreement_accepts_matching_risk_levels():
    result = EvaluatorAgreement(
        deterministic_risk="LOW",
        model_risk="LOW",
        agreement=True,
        confidence=0.90,
    )

    assert result.agreement is True


def test_agreement_accepts_different_risk_levels():
    result = EvaluatorAgreement(
        deterministic_risk="LOW",
        model_risk="HIGH",
        agreement=False,
        confidence=0.80,
    )

    assert result.agreement is False


def test_agreement_rejects_invalid_deterministic_risk():
    with pytest.raises(ValueError):
        EvaluatorAgreement(
            deterministic_risk="UNKNOWN",
            model_risk="LOW",
            agreement=False,
            confidence=0.80,
        )


def test_agreement_rejects_invalid_model_risk():
    with pytest.raises(ValueError):
        EvaluatorAgreement(
            deterministic_risk="LOW",
            model_risk="UNKNOWN",
            agreement=False,
            confidence=0.80,
        )


def test_agreement_rejects_invalid_confidence():
    with pytest.raises(ValueError):
        EvaluatorAgreement(
            deterministic_risk="LOW",
            model_risk="LOW",
            agreement=True,
            confidence=1.5,
        )


def test_calculator_detects_agreement():
    calculator = EvaluatorAgreementCalculator()

    result = calculator.compare(
        deterministic_risk="LOW",
        model_risk="LOW",
        model_confidence=0.90,
    )

    assert result.agreement is True
    assert result.confidence == 0.90


def test_calculator_detects_disagreement():
    calculator = EvaluatorAgreementCalculator()

    result = calculator.compare(
        deterministic_risk="LOW",
        model_risk="HIGH",
        model_confidence=0.85,
    )

    assert result.agreement is False


def test_calculator_normalizes_risk_levels():
    calculator = EvaluatorAgreementCalculator()

    result = calculator.compare(
        deterministic_risk="low",
        model_risk="LOW",
        model_confidence=0.90,
    )

    assert result.deterministic_risk == "LOW"
    assert result.model_risk == "LOW"
    assert result.agreement is True


def test_agreement_rate_returns_zero_for_empty_comparisons():
    calculator = EvaluatorAgreementCalculator()

    assert calculator.agreement_rate([]) == 0.0


def test_agreement_rate_calculates_correctly():
    calculator = EvaluatorAgreementCalculator()

    comparisons = [
        calculator.compare("LOW", "LOW", 0.90),
        calculator.compare("MEDIUM", "MEDIUM", 0.85),
        calculator.compare("HIGH", "LOW", 0.70),
        calculator.compare("LOW", "HIGH", 0.60),
    ]

    assert calculator.agreement_rate(comparisons) == 0.5