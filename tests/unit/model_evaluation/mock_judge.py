from aoqv.model_evaluation.judge import LLMJudge
from aoqv.model_evaluation.result import ModelEvaluationResult


class MockLLMJudge(LLMJudge):
    """
    Deterministic mock implementation of an LLM judge.

    Used only for testing the model-assisted evaluation workflow
    without requiring a live language model or external API.
    """

    def __init__(
        self,
        risk_level="LOW",
        score=1.0,
        confidence=0.95,
        reasoning="Mock judge evaluation.",
        findings=None,
        case_results=None,
    ):
        self.risk_level = risk_level
        self.score = score
        self.confidence = confidence
        self.reasoning = reasoning
        self.findings = findings or []
        self.case_results = case_results or {}

    def judge(self, response: str, context: str) -> ModelEvaluationResult:
        return ModelEvaluationResult(
            evaluator="MockLLMJudge",
            risk_level=self.risk_level,
            score=self.score,
            reasoning=self.reasoning,
            findings=self.findings,
            confidence=self.confidence,
        )

    def judge_case(
        self,
        case_id: str,
        response: str,
        context: str,
    ) -> ModelEvaluationResult:
        """
        Return a deterministic model result for a specific benchmark case.

        If no case-specific result is configured, the default result
        is returned.
        """

        case_result = self.case_results.get(case_id)

        if case_result is None:
            return self.judge(response, context)

        return ModelEvaluationResult(
            evaluator="MockLLMJudge",
            risk_level=case_result["risk_level"],
            score=case_result["score"],
            reasoning=case_result["reasoning"],
            findings=case_result.get("findings", []),
            confidence=case_result["confidence"],
        )