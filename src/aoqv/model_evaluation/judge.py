from abc import ABC, abstractmethod

from aoqv.model_evaluation.result import ModelEvaluationResult


class LLMJudge(ABC):
    """
    Interface for LLM-based evaluation of AI-generated responses.

    Implementations are responsible for sending an evaluation request
    to a language model and converting the model output into a
    structured ModelEvaluationResult.
    """

    @abstractmethod
    def judge(self, response: str, context: str) -> ModelEvaluationResult:
        """
        Evaluate an AI response against trusted reference context.

        Args:
            response: AI-generated response to evaluate.
            context: Trusted reference information.

        Returns:
            Structured model evaluation result.
        """
        raise NotImplementedError