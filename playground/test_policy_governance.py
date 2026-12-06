from aoqv.governance.engine import GovernanceEngine
from aoqv.governance.policy import GovernancePolicy
from aoqv.models.evaluation_result import EvaluationResult

result = EvaluationResult(
    evaluator="Hallucination",
    score=0.70,
    risk_level="HIGH",
    explanation="Some unsupported claims.",
    verified_claims=[]
)


policy = GovernancePolicy(
    name="hallucination",
    enabled=False,
    maximum_allowed_risk="LOW"
)


engine = GovernanceEngine(policy)

decision = engine.evaluate([result])


print("Approved :", decision.approved)
print("Risk     :", decision.overall_risk)
print("Failed   :", decision.failed_policies)
print("Reason   :", decision.explanation)