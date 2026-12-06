from dataclasses import dataclass


@dataclass
class GovernanceDecision:
    approved: bool
    overall_risk: str
    failed_policies: list[str]
    explanation: str