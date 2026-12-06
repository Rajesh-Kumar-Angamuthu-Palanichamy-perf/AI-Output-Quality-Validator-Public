from aoqv.evaluation.base_evaluator import BaseEvaluator


class EvaluatorRegistry:

    def __init__(self):
        self._evaluators = []

    def register(self, evaluator: BaseEvaluator):

        self._evaluators.append(evaluator)

    @property
    def evaluators(self):

        return self._evaluators