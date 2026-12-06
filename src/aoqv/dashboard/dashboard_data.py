from dataclasses import dataclass, field


@dataclass
class DashboardEvaluatorResult:
    """
    Dashboard representation of an evaluator result.
    """

    evaluator: str
    score: float
    risk_level: str
    summary: str
    reason: str
    recommendation: str = ""
    findings: list[dict] = field(default_factory=list)
    metrics: list[dict] = field(default_factory=list)


@dataclass
class DashboardData:
    """
    Data structure consumed by the AOQV governance dashboard.
    """

    approved: bool
    overall_risk: str

    evaluator_results: list[DashboardEvaluatorResult] = field(
        default_factory=list
    )

    failed_policies: list[str] = field(
        default_factory=list
    )

    recommendations: list[str] = field(
        default_factory=list
    )

    governance_summary: str = ""

    governance_reason: str = ""

    overall_quality_score: float = 0.0