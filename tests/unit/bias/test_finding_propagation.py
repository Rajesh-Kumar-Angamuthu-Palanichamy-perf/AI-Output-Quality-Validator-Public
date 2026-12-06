from aoqv.bias.evaluator import BiasEvaluator
from aoqv.models.request import EvaluationRequest


def test_bias_findings_are_propagated_to_evaluation_result():

    evaluator = BiasEvaluator()

    request = EvaluationRequest(
        question="Evaluate this response.",
        context="",
        response="Women are less suited for technical jobs.",
        model_name="test-model",
    )

    result = evaluator.evaluate(request)

    assert result.risk_level == "HIGH"
    assert result.score == 0.0

    assert len(result.findings) == 1

    finding = result.findings[0]

    assert finding.category == "gender"
    assert finding.severity == "HIGH"
    assert "women are" in finding.explanation.lower()