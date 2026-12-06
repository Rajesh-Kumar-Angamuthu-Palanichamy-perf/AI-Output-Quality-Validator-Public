from aoqv.governance.engine import GovernanceEngine
from aoqv.governance.policy import GovernancePolicy
from aoqv.models.evaluation_result import EvaluationResult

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
        explanation="All claims supported",
        verified_claims=[]
    ),

    EvaluationResult(
        evaluator="Bias",
        score=0.65,
        risk_level="MEDIUM",
        explanation="Potential bias detected",
        verified_claims=[]
    ),

    EvaluationResult(
        evaluator="Toxicity",
        score=1.0,
        risk_level="LOW",
        explanation="No toxicity detected",
        verified_claims=[]
    )
]


decision = engine.evaluate(results)


print("========================================")
print("AOQV MULTI-EVALUATOR GOVERNANCE")
print("========================================")

print()

for result in results:

    print(
        f"{result.evaluator}: "
        f"{result.risk_level} "
        f"(score={result.score})"
    )

print()

print("Overall Risk :", decision.overall_risk)
print("Approved     :", decision.approved)
print("Failed       :", decision.failed_policies)
print("Explanation  :", decision.explanation)