from dataclasses import dataclass


@dataclass
class GovernancePolicy:
    name: str
    enabled: bool
    maximum_allowed_risk: str