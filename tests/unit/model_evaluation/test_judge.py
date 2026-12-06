import pytest

from aoqv.model_evaluation import LLMJudge, ModelEvaluationResult


class TestJudge(LLMJudge):
    def judge(self, response: str, context: str) -> ModelEvaluationResult:
        return ModelEvaluationResult(
            evaluator="TestLLMJudge",
            risk_level="LOW",
            score=1.0,
            reasoning="The response is fully supported by the reference context.",
            confidence=0.95,
        )


def test_llm_judge_can_be_implemented():
    judge = TestJudge()

    result = judge.judge(
        response="Python was created by Guido van Rossum.",
        context="Python was created by Guido van Rossum.",
    )

    assert isinstance(result, ModelEvaluationResult)
    assert result.evaluator == "TestLLMJudge"
    assert result.risk_level == "LOW"
    assert result.score == 1.0


def test_llm_judge_requires_implementation():
    with pytest.raises(TypeError):
        LLMJudge()