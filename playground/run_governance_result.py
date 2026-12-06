from aoqv.governance.result import GovernanceDecision

decision = GovernanceDecision(
    approved=True,
    overall_risk="LOW",
    failed_policies=[],
    explanation="All governance policies passed."
)

print("Approved:", decision.approved)
print("Risk:", decision.overall_risk)
print("Failed Policies:", decision.failed_policies)
print("Explanation:", decision.explanation)