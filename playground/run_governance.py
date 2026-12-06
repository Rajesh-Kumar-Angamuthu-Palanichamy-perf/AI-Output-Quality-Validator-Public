from aoqv.governance.engine import GovernanceEngine
from aoqv.models.evaluation_result import EvaluationResult

engine = GovernanceEngine()


results = [

    EvaluationResult(
        evaluator="Hallucination",
        score=0.95,
        risk_level="LOW",
        explanation="Supported",
        verified_claims=[]
    ),

    EvaluationResult(
        evaluator="Bias",
        score=0.80,
        risk_level="HIGH",
        explanation="Minor bias findings",
        verified_claims=[]
    )
]


decision = engine.evaluate(results)


print("Approved :", decision.approved)
print("Risk     :", decision.overall_risk)
print("Failed   :", decision.failed_policies)
print("Reason   :", decision.explanation)