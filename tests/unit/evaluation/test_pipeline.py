from aoqv.evaluation.base_evaluator import BaseEvaluator
from aoqv.evaluation.pipeline import EvaluationPipeline
from aoqv.models.evaluation_result import EvaluationResult
from aoqv.models.request import EvaluationRequest


class DummyEvaluator(BaseEvaluator):

    def evaluate(self, request):

        return EvaluationResult(
            evaluator="Dummy",
            score=0.8,
            risk_level="LOW",
            explanation="Pipeline Test"
        )


def test_pipeline_execution():

    pipeline = EvaluationPipeline()

    pipeline.register(DummyEvaluator())

    request = EvaluationRequest(
        question="Test",
        context="Test",
        response="Test",
        model_name="test"
    )

    results = pipeline.run(request)

    assert len(results) == 1
    assert results[0].score == 0.8