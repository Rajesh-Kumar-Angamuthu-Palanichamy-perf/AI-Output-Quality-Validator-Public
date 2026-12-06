from dataclasses import dataclass, field

from aoqv.explainability.explanation import Explanation
from aoqv.explainability.governance_explanation import (
    GovernanceExplanation,
)


@dataclass
class ExplainabilityReport:
    """
    Unified AOQV explainability report.

    Combines individual evaluator explanations
    with the final governance decision.
    """

    evaluator_explanations: list[Explanation] = field(default_factory=list)

    governance_explanation: GovernanceExplanation | None = None

    overall_risk: str = ""

    approved: bool = False

    recommendations: list[str] = field(default_factory=list)