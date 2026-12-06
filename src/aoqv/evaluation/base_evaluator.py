from abc import ABC, abstractmethod

from aoqv.models.evaluation_result import EvaluationResult
from aoqv.models.request import EvaluationRequest


class BaseEvaluator(ABC):
    """
    Base class for all evaluators.
    """

    @abstractmethod
    def evaluate(
        self,
        request: EvaluationRequest,
    ) -> EvaluationResult:
        """
        Evaluate an AI response.
        """
