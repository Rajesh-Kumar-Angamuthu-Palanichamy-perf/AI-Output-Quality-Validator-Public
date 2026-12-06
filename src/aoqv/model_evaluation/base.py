from abc import ABC, abstractmethod


class ModelEvaluator(ABC):
    """
    Base interface for model-assisted AI output evaluation.

    Implementations must evaluate an AI response against trusted
    reference context and return a structured evaluation result.
    """

    @abstractmethod
    def evaluate(self, response: str, context: str):
        """
        Evaluate an AI response against reference context.

        Args:
            response: AI-generated response to evaluate.
            context: Trusted reference information.

        Returns:
            A structured model-assisted evaluation result.
        """
        raise NotImplementedError