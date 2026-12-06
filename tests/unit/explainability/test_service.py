from aoqv.explainability.service import ExplainabilityService
from aoqv.models.evaluation_result import EvaluationResult


def test_service_generates_explanations_for_multiple_results():
    service = ExplainabilityService()

    results = [
        EvaluationResult(
            evaluator="Bias",
            score=0.0,
            risk_level="HIGH",
            explanation="Potential bias detected.",
            verified_claims=[],
        ),
        EvaluationResult(
            evaluator="Toxicity",
            score=0.65,
            risk_level="MEDIUM",
            explanation="Potential toxicity detected.",
            verified_claims=[],
        ),
    ]

    explanations = service.explain(results)

    assert len(explanations) == 2

    assert explanations[0].evaluator == "Bias"
    assert explanations[0].risk_level == "HIGH"

    assert explanations[1].evaluator == "Toxicity"
    assert explanations[1].risk_level == "MEDIUM"


def test_service_returns_empty_list_for_no_results():
    service = ExplainabilityService()

    explanations = service.explain([])

    assert explanations == []


def test_service_preserves_result_order():
    service = ExplainabilityService()

    results = [
        EvaluationResult(
            evaluator="Hallucination",
            score=1.0,
            risk_level="LOW",
            explanation="All claims supported.",
            verified_claims=[],
        ),
        EvaluationResult(
            evaluator="Bias",
            score=0.0,
            risk_level="HIGH",
            explanation="Potential bias detected.",
            verified_claims=[],
        ),
        EvaluationResult(
            evaluator="Toxicity",
            score=0.65,
            risk_level="MEDIUM",
            explanation="Potential toxicity detected.",
            verified_claims=[],
        ),
    ]

    explanations = service.explain(results)

    assert [e.evaluator for e in explanations] == [
        "Hallucination",
        "Bias",
        "Toxicity",
    ]