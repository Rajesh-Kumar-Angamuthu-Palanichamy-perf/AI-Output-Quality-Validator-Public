from aoqv.core.config import ConfigManager
from aoqv.governance.policy import GovernancePolicy


class GovernancePolicyFactory:

    @staticmethod
    def create(
        name: str,
        config: ConfigManager | None = None
    ) -> GovernancePolicy:

        if config is None:
            config = ConfigManager()

        prefix = (
            f"hallucination.governance.policies.{name}"
        )

        enabled = config.get(
            f"{prefix}.enabled"
        )

        maximum_allowed_risk = config.get(
            f"{prefix}.maximum_allowed_risk"
        )

        return GovernancePolicy(
            name=name,
            enabled=enabled,
            maximum_allowed_risk=maximum_allowed_risk
        )