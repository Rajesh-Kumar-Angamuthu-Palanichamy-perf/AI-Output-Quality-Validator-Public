from aoqv.governance.policy import GovernancePolicy

policy = GovernancePolicy(
    name="hallucination",
    enabled=True,
    maximum_allowed_risk="MEDIUM"
)

print("Name:", policy.name)
print("Enabled:", policy.enabled)
print("Maximum Risk:", policy.maximum_allowed_risk)