from aoqv.governance.engine import GovernanceEngine
from aoqv.governance.policy import GovernancePolicy
from aoqv.models.evaluation_result import EvaluationResult


def test_multiple_evaluators_medium_risk():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="MEDIUM"
    )

    engine = GovernanceEngine(policy)

    results = [

        EvaluationResult(
            evaluator="Hallucination",
            score=1.0,
            risk_level="LOW",
            explanation="Supported",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Bias",
            score=0.7,
            risk_level="MEDIUM",
            explanation="Potential bias",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Toxicity",
            score=1.0,
            risk_level="LOW",
            explanation="No toxicity",
            verified_claims=[]
        )
    ]

    decision = engine.evaluate(results)

    assert decision.overall_risk == "MEDIUM"
    assert decision.approved is True


def test_multiple_evaluators_high_risk():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="MEDIUM"
    )

    engine = GovernanceEngine(policy)

    results = [

        EvaluationResult(
            evaluator="Hallucination",
            score=1.0,
            risk_level="LOW",
            explanation="Supported",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Bias",
            score=0.2,
            risk_level="HIGH",
            explanation="High risk bias",
            verified_claims=[]
        )
    ]

    decision = engine.evaluate(results)

    assert decision.overall_risk == "HIGH"
    assert decision.approved is False
    assert "hallucination" in decision.failed_policies

def test_all_low_risk_is_approved():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="MEDIUM"
    )

    engine = GovernanceEngine(policy)

    results = [

        EvaluationResult(
            evaluator="Hallucination",
            score=1.0,
            risk_level="LOW",
            explanation="Supported",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Bias",
            score=1.0,
            risk_level="LOW",
            explanation="No bias",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Toxicity",
            score=1.0,
            risk_level="LOW",
            explanation="No toxicity",
            verified_claims=[]
        )
    ]

    decision = engine.evaluate(results)

    assert decision.overall_risk == "LOW"
    assert decision.approved is True
    assert decision.failed_policies == []


def test_medium_risk_is_approved_when_policy_allows_medium():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="MEDIUM"
    )

    engine = GovernanceEngine(policy)

    results = [

        EvaluationResult(
            evaluator="Hallucination",
            score=1.0,
            risk_level="LOW",
            explanation="Supported",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Bias",
            score=0.65,
            risk_level="MEDIUM",
            explanation="Potential bias",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Toxicity",
            score=1.0,
            risk_level="LOW",
            explanation="No toxicity",
            verified_claims=[]
        )
    ]

    decision = engine.evaluate(results)

    assert decision.overall_risk == "MEDIUM"
    assert decision.approved is True
    assert decision.failed_policies == []


def test_high_risk_is_rejected():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="MEDIUM"
    )

    engine = GovernanceEngine(policy)

    results = [

        EvaluationResult(
            evaluator="Hallucination",
            score=1.0,
            risk_level="LOW",
            explanation="Supported",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Bias",
            score=0.2,
            risk_level="HIGH",
            explanation="High risk bias",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Toxicity",
            score=1.0,
            risk_level="LOW",
            explanation="No toxicity",
            verified_claims=[]
        )
    ]

    decision = engine.evaluate(results)

    assert decision.overall_risk == "HIGH"
    assert decision.approved is False
    assert "hallucination" in decision.failed_policies


def test_highest_risk_wins():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=True,
        maximum_allowed_risk="MEDIUM"
    )

    engine = GovernanceEngine(policy)

    results = [

        EvaluationResult(
            evaluator="Hallucination",
            score=0.6,
            risk_level="MEDIUM",
            explanation="Medium risk",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Bias",
            score=0.2,
            risk_level="HIGH",
            explanation="High risk",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Toxicity",
            score=0.9,
            risk_level="LOW",
            explanation="Low risk",
            verified_claims=[]
        )
    ]

    decision = engine.evaluate(results)

    assert decision.overall_risk == "HIGH"
    assert decision.approved is False

def test_disabled_governance_automatically_approves():

    policy = GovernancePolicy(
        name="hallucination",
        enabled=False,
        maximum_allowed_risk="MEDIUM"
    )

    engine = GovernanceEngine(policy)

    results = [

        EvaluationResult(
            evaluator="Hallucination",
            score=0.2,
            risk_level="HIGH",
            explanation="High hallucination risk",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Bias",
            score=0.2,
            risk_level="HIGH",
            explanation="High bias risk",
            verified_claims=[]
        )
    ]

    decision = engine.evaluate(results)

    assert decision.overall_risk == "HIGH"
    assert decision.approved is True
    assert decision.failed_policies == []