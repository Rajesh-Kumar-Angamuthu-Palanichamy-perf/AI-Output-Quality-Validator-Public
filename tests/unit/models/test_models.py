from aoqv.models.evaluation_result import EvaluationResult
from aoqv.models.request import EvaluationRequest


def test_evaluation_request_creation():

    request = EvaluationRequest(
        question="Who created Python?",
        context="Python was created by Guido van Rossum",
        response="Guido van Rossum",
        model_name="llama3.1"
    )

    assert request.model_name == "llama3.1"



def test_evaluation_result_creation():

    result = EvaluationResult(
        evaluator="Hallucination",
        score=0.95,
        risk_level="LOW",
        explanation="Supported"
    )

    assert result.score == 0.95