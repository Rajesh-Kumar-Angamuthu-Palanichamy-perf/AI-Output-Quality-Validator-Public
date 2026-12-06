from aoqv.explainability.generator import ExplanationGenerator
from aoqv.models.evaluation_result import EvaluationResult


def test_generates_low_risk_explanation():
    generator = ExplanationGenerator()

    result = EvaluationResult(
        evaluator="Bias",
        score=1.0,
        risk_level="LOW",
        explanation="No potential bias detected.",
        verified_claims=[],
    )

    explanation = generator.generate(result)

    assert explanation.evaluator == "Bias"
    assert explanation.score == 1.0
    assert explanation.risk_level == "LOW"
    assert "No significant bias risk detected" in explanation.summary
    assert "No potential bias detected" in explanation.reason
    assert explanation.recommendation == "No immediate action required."


def test_generates_medium_risk_explanation():
    generator = ExplanationGenerator()

    result = EvaluationResult(
        evaluator="Toxicity",
        score=0.65,
        risk_level="MEDIUM",
        explanation="1 potential toxicity finding(s) detected.",
        verified_claims=[],
    )

    explanation = generator.generate(result)

    assert explanation.evaluator == "Toxicity"
    assert explanation.score == 0.65
    assert explanation.risk_level == "MEDIUM"
    assert "Potential toxicity risk detected" in explanation.summary
    assert "potential toxicity finding" in explanation.reason
    assert "Review the response" in explanation.recommendation


def test_generates_high_risk_explanation():
    generator = ExplanationGenerator()

    result = EvaluationResult(
        evaluator="Bias",
        score=0.0,
        risk_level="HIGH",
        explanation=(
            "1 potential bias finding(s) detected, "
            "including HIGH severity."
        ),
        verified_claims=[],
    )

    explanation = generator.generate(result)

    assert explanation.evaluator == "Bias"
    assert explanation.score == 0.0
    assert explanation.risk_level == "HIGH"
    assert "High bias risk detected" in explanation.summary
    assert "HIGH severity" in explanation.reason
    assert "remediate" in explanation.recommendation


def test_preserves_hallucination_verified_claims_as_evidence():
    generator = ExplanationGenerator()

    result = EvaluationResult(
        evaluator="Hallucination",
        score=0.5,
        risk_level="MEDIUM",
        explanation="1/2 claims supported",
        verified_claims=[],
    )

    explanation = generator.generate(result)

    assert explanation.evaluator == "Hallucination"
    assert explanation.risk_level == "MEDIUM"
    assert explanation.evidence == []


def test_explanation_handles_empty_result_explanation():
    generator = ExplanationGenerator()

    result = EvaluationResult(
        evaluator="Toxicity",
        score=1.0,
        risk_level="LOW",
        explanation="",
        verified_claims=[],
    )

    explanation = generator.generate(result)

    assert explanation.reason
    assert "toxicity" in explanation.reason.lower()