from aoqv.core.logger import get_logger
from aoqv.evaluation.registry import EvaluatorRegistry
from aoqv.models.request import EvaluationRequest


class EvaluationPipeline:
    """
    Executes registered evaluators.
    """

    def __init__(self):
        self.registry = EvaluatorRegistry()
        self.logger = get_logger(__name__)

    def register(self, evaluator):
        self.registry.register(evaluator)

    def run(self, request: EvaluationRequest):

        self.logger.info(
            "Evaluation pipeline started"
        )

        results = []

        for evaluator in self.registry.evaluators:

            self.logger.info(
                f"Running evaluator: {evaluator.__class__.__name__}"
            )

            result = evaluator.evaluate(request)

            results.append(result)

            self.logger.info(
                f"Completed evaluator: {evaluator.__class__.__name__}"
            )

        self.logger.info(
            "Evaluation pipeline completed"
        )

        return results