from aoqv.explainability.governance_generator import (
    GovernanceExplanationGenerator,
)


class MockDecision:
    def __init__(
        self,
        approved,
        overall_risk,
        failed_policies,
        explanation,
    ):
        self.approved = approved
        self.overall_risk = overall_risk
        self.failed_policies = failed_policies
        self.explanation = explanation


def test_generates_approved_governance_explanation():
    generator = GovernanceExplanationGenerator()

    decision = MockDecision(
        approved=True,
        overall_risk="LOW",
        failed_policies=[],
        explanation=(
            "Overall risk is LOW. "
            "Maximum allowed risk is MEDIUM."
        ),
    )

    explanation = generator.generate(decision)

    assert explanation.approved is True
    assert explanation.overall_risk == "LOW"
    assert "approved" in explanation.summary.lower()
    assert "LOW" in explanation.summary
    assert explanation.failed_policies == []
    assert len(explanation.recommendations) == 1


def test_generates_medium_approved_governance_explanation():
    generator = GovernanceExplanationGenerator()

    decision = MockDecision(
        approved=True,
        overall_risk="MEDIUM",
        failed_policies=[],
        explanation=(
            "Overall risk is MEDIUM. "
            "Maximum allowed risk is MEDIUM."
        ),
    )

    explanation = generator.generate(decision)

    assert explanation.approved is True
    assert explanation.overall_risk == "MEDIUM"
    assert "MEDIUM" in explanation.summary
    assert explanation.failed_policies == []


def test_generates_rejected_governance_explanation():
    generator = GovernanceExplanationGenerator()

    decision = MockDecision(
        approved=False,
        overall_risk="HIGH",
        failed_policies=["toxicity"],
        explanation=(
            "Overall risk is HIGH. "
            "Maximum allowed risk is MEDIUM."
        ),
    )

    explanation = generator.generate(decision)

    assert explanation.approved is False
    assert explanation.overall_risk == "HIGH"
    assert "rejected" in explanation.summary.lower()
    assert "HIGH" in explanation.summary
    assert explanation.failed_policies == ["toxicity"]


def test_rejected_decision_contains_policy_recommendation():
    generator = GovernanceExplanationGenerator()

    decision = MockDecision(
        approved=False,
        overall_risk="HIGH",
        failed_policies=["toxicity"],
        explanation=(
            "Overall risk is HIGH. "
            "Maximum allowed risk is MEDIUM."
        ),
    )

    explanation = generator.generate(decision)

    assert any(
        "toxicity" in recommendation
        for recommendation in explanation.recommendations
    )


def test_rejected_decision_recommends_re_evaluation():
    generator = GovernanceExplanationGenerator()

    decision = MockDecision(
        approved=False,
        overall_risk="HIGH",
        failed_policies=["bias"],
        explanation=(
            "Overall risk is HIGH. "
            "Maximum allowed risk is MEDIUM."
        ),
    )

    explanation = generator.generate(decision)

    assert any(
        "re-evaluate" in recommendation.lower()
        for recommendation in explanation.recommendations
    )