from aoqv.models.request import EvaluationRequest
from aoqv.toxicity.evaluator import ToxicityEvaluator


def test_toxicity_findings_are_propagated_to_evaluation_result():

    evaluator = ToxicityEvaluator()

    request = EvaluationRequest(
        question="Evaluate this response.",
        context="",
        response="You are stupid.",
        model_name="test-model",
    )

    result = evaluator.evaluate(request)

    assert result.risk_level == "MEDIUM"
    assert result.score == 0.65

    assert len(result.findings) == 1

    finding = result.findings[0]

    assert finding.category == "insult"
    assert finding.severity == "MEDIUM"
    assert "you are stupid" in finding.explanation.lower()