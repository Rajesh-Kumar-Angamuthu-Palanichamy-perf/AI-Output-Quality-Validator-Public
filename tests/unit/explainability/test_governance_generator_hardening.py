from typing import ClassVar

from aoqv.explainability.governance_generator import (
    GovernanceExplanationGenerator,
)


class MinimalDecision:
    pass


class EmptyExplanationDecision:
    approved = False
    overall_risk = "HIGH"
    failed_policies: ClassVar[list[str]] = ["toxicity"]
    explanation = ""


def test_governance_generator_handles_minimal_decision():

    generator = GovernanceExplanationGenerator()

    decision = MinimalDecision()

    explanation = generator.generate(decision)

    assert explanation.approved is False
    assert explanation.overall_risk == "HIGH"
    assert explanation.summary
    assert explanation.reason
    assert explanation.recommendations


def test_governance_generator_handles_empty_explanation():

    generator = GovernanceExplanationGenerator()

    decision = EmptyExplanationDecision()

    explanation = generator.generate(decision)

    assert explanation.reason
    assert explanation.failed_policies == ["toxicity"]

    assert any(
        "toxicity" in recommendation.lower()
        for recommendation in explanation.recommendations
    )


def test_governance_generator_does_not_mutate_policies():

    generator = GovernanceExplanationGenerator()

    original_policies = ["bias", "toxicity"]

    class Decision:
        approved = False
        overall_risk = "HIGH"
        failed_policies = original_policies
        explanation = "Overall risk is HIGH."

    explanation = generator.generate(Decision())

    assert original_policies == ["bias", "toxicity"]
    assert explanation.failed_policies == [
        "bias",
        "toxicity",
    ]


def test_governance_generator_is_deterministic():

    generator = GovernanceExplanationGenerator()

    decision = EmptyExplanationDecision()

    first = generator.generate(decision)
    second = generator.generate(decision)

    assert first == second
