from dataclasses import dataclass
from datetime import datetime

from aoqv.models.evaluation_result import EvaluationResult


@dataclass
class GovernanceReport:
    """
    Represents the final AI governance evaluation report.
    """

    request_id: str
    model_name: str
    results: list[EvaluationResult]

    started_at: datetime
    completed_at: datetime

    overall_risk: str = "UNKNOWN"

    @property
    def execution_time_seconds(self) -> float:
        return (
            self.completed_at - self.started_at
        ).total_seconds()