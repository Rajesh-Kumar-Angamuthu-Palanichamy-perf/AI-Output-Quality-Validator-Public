import pytest

from aoqv.model_evaluation.prompt import JudgePromptBuilder
from aoqv.model_evaluation.provider import LLMProvider


class TestProvider(LLMProvider):
    def generate(self, prompt: str) -> str:
        return "LOW"


def test_llm_provider_can_be_implemented():
    provider = TestProvider()

    result = provider.generate("Test prompt.")

    assert result == "LOW"


def test_llm_provider_requires_implementation():
    with pytest.raises(TypeError):
        LLMProvider()


def test_judge_prompt_contains_reference_context():
    builder = JudgePromptBuilder()

    prompt = builder.build(
        response="Python was created by Guido van Rossum.",
        context="Python was created by Guido van Rossum.",
    )

    assert "Python was created by Guido van Rossum." in prompt


def test_judge_prompt_contains_ai_response():
    builder = JudgePromptBuilder()

    prompt = builder.build(
        response="Python was created in 1995.",
        context="Python was created by Guido van Rossum in 1991.",
    )

    assert "Python was created in 1995." in prompt


def test_judge_prompt_requires_structured_evaluation():
    builder = JudgePromptBuilder()

    prompt = builder.build(
        response="Test response.",
        context="Test context.",
    )

    assert '"risk_level"' in prompt
    assert '"score"' in prompt
    assert '"confidence"' in prompt
    assert '"reasoning"' in prompt
    assert '"findings"' in prompt
