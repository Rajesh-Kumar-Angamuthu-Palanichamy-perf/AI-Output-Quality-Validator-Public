from aoqv.governance.engine import GovernanceEngine
from aoqv.governance.policy import GovernancePolicy
from aoqv.models.evaluation_result import EvaluationResult


def create_result(risk_level):

    return EvaluationResult(
        evaluator="Hallucination",
        score=0.80,
        risk_level=risk_level,
        explanation="Test",
        verified_claims=[]
    )


def test_medium_risk_allowed():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="MEDIUM"
    )

    engine = GovernanceEngine(policy)

    decision = engine.evaluate(
        [create_result("MEDIUM")]
    )

    assert decision.approved is True
    assert decision.overall_risk == "MEDIUM"
    assert decision.failed_policies == []


def test_medium_risk_rejected_when_policy_is_low():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="LOW"
    )

    engine = GovernanceEngine(policy)

    decision = engine.evaluate(
        [create_result("MEDIUM")]
    )

    assert decision.approved is False
    assert decision.overall_risk == "MEDIUM"
    assert decision.failed_policies == ["hallucination"]


def test_high_risk_rejected():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="MEDIUM"
    )

    engine = GovernanceEngine(policy)

    decision = engine.evaluate(
        [create_result("HIGH")]
    )

    assert decision.approved is False
    assert decision.overall_risk == "HIGH"


def test_low_risk_approved():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="LOW"
    )

    engine = GovernanceEngine(policy)

    decision = engine.evaluate(
        [create_result("LOW")]
    )

    assert decision.approved is True


def test_disabled_policy():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=False,
        maximum_allowed_risk="LOW"
    )

    engine = GovernanceEngine(policy)

    decision = engine.evaluate(
        [create_result("HIGH")]
    )

    assert decision.approved is True
