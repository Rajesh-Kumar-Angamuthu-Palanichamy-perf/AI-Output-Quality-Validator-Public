from aoqv.evaluation.base_evaluator import BaseEvaluator
from aoqv.evaluation.registry import EvaluatorRegistry
from aoqv.models.evaluation_result import EvaluationResult


class DummyEvaluator(BaseEvaluator):

    def evaluate(self, request):

        return EvaluationResult(
            evaluator="Dummy",
            score=1,
            risk_level="LOW",
            explanation="Working"
        )


def test_registry_registers_evaluator():

    registry = EvaluatorRegistry()

    registry.register(DummyEvaluator())

    assert len(registry.evaluators) == 1