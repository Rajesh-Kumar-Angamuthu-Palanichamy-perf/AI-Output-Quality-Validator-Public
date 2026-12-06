from aoqv.core.config import ConfigManager

config = ConfigManager()


print(
    "Governance Enabled:",
    config.get(
        "hallucination.governance.policies.hallucination.enabled"
    )
)

print(
    "Maximum Allowed Risk:",
    config.get(
        "hallucination.governance.policies.hallucination.maximum_allowed_risk"
    )
)