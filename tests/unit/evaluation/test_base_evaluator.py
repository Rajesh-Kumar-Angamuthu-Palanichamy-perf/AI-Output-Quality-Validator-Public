from aoqv.evaluation.base_evaluator import BaseEvaluator
from aoqv.models.evaluation_result import EvaluationResult
from aoqv.models.request import EvaluationRequest


class DummyEvaluator(BaseEvaluator):

    def evaluate(self, request):

        return EvaluationResult(
            evaluator="Dummy",
            score=1.0,
            risk_level="LOW",
            explanation="Working"
        )


def test_base_evaluator():

    evaluator = DummyEvaluator()

    request = EvaluationRequest(
        question="Test",
        context="Test",
        response="Test",
        model_name="test-model"
    )

    result = evaluator.evaluate(request)

    assert result.score == 1.0