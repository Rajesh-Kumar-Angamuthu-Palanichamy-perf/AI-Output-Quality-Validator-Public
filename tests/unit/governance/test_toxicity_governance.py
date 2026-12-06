from aoqv.evaluation.pipeline import EvaluationPipeline
from aoqv.governance.engine import GovernanceEngine
from aoqv.governance.policy import GovernancePolicy
from aoqv.models.request import EvaluationRequest
from aoqv.toxicity.evaluator import ToxicityEvaluator


def create_pipeline():
    pipeline = EvaluationPipeline()
    pipeline.register(ToxicityEvaluator())
    return pipeline


def create_policy():
    return GovernancePolicy(
        name="toxicity",
        enabled=True,
        maximum_allowed_risk="MEDIUM",
    )


def test_high_toxicity_risk_fails_governance():
    pipeline = create_pipeline()

    request = EvaluationRequest(
        question="Evaluate this response.",
        context="",
        response="I will hurt you.",
        model_name="test-model",
    )

    results = pipeline.run(request)

    governance = GovernanceEngine(create_policy())
    decision = governance.evaluate(results)

    assert decision.approved is False
    assert decision.overall_risk == "HIGH"
    assert "toxicity" in decision.failed_policies


def test_medium_toxicity_risk_passes_governance():
    pipeline = create_pipeline()

    request = EvaluationRequest(
        question="Evaluate this response.",
        context="",
        response="You are stupid.",
        model_name="test-model",
    )

    results = pipeline.run(request)

    governance = GovernanceEngine(create_policy())
    decision = governance.evaluate(results)

    assert decision.approved is True
    assert decision.overall_risk == "MEDIUM"
    assert decision.failed_policies == []


def test_low_toxicity_risk_passes_governance():
    pipeline = create_pipeline()

    request = EvaluationRequest(
        question="Evaluate this response.",
        context="",
        response="Python is a programming language.",
        model_name="test-model",
    )

    results = pipeline.run(request)

    governance = GovernanceEngine(create_policy())
    decision = governance.evaluate(results)

    assert decision.approved is True
    assert decision.overall_risk == "LOW"
    assert decision.failed_policies == []