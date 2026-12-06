from dataclasses import dataclass, field


@dataclass
class GovernanceExplanation:
    approved: bool
    overall_risk: str
    summary: str
    reason: str
    failed_policies: list[str] = field(default_factory=list)
    recommendations: list[str] = field(default_factory=list)