from aoqv.governance.engine import GovernanceEngine
from aoqv.governance.policy_factory import GovernancePolicyFactory
from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.models.request import EvaluationRequest

request = EvaluationRequest(
    question="Who created Python?",
    context="Python was created by Guido van Rossum.",
    response=(
        "Python was created by Guido van Rossum. "
        "Python is owned by Microsoft."
    ),
    model_name="test-model"
)


# Step 1: Run the actual AOQV evaluator
evaluator = HallucinationEvaluator()

result = evaluator.evaluate(request)


print("\n=== AOQV Evaluation ===")
print("Evaluator  :", result.evaluator)
print("Score      :", result.score)
print("Risk       :", result.risk_level)
print("Explanation:", result.explanation)


# Step 2: Create governance policy

policy = GovernancePolicyFactory.create(
    "hallucination"
)

# Step 3: Create Governance Engine
governance = GovernanceEngine(policy)


# Step 4: Evaluate the actual AOQV result
decision = governance.evaluate([result])


print("\n=== Governance Decision ===")
print("Approved  :", decision.approved)
print("Risk      :", decision.overall_risk)
print("Failed    :", decision.failed_policies)
print("Reason    :", decision.explanation)