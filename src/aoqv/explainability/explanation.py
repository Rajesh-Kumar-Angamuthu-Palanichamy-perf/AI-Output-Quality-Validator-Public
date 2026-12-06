from dataclasses import dataclass, field


@dataclass
class Explanation:
    evaluator: str
    score: float
    risk_level: str
    summary: str
    reason: str
    evidence: list[str] = field(default_factory=list)
    recommendation: str = ""
    findings: list[dict] = field(default_factory=list)