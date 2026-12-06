from aoqv.governance.policy_factory import GovernancePolicyFactory

policy = GovernancePolicyFactory.create(
    "hallucination"
)


print("Policy Name:", policy.name)
print("Enabled:", policy.enabled)
print(
    "Maximum Risk:",
    policy.maximum_allowed_risk
)