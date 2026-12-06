from copy import deepcopy
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class AuditRecord:
    """
    Immutable-style audit record for an AOQV evaluation execution.

    The record captures the inputs, execution metadata, evaluation
    results, governance outcome, and quality metrics needed to trace
    an evaluation after execution.
    """

    request_id: str
    timestamp: datetime
    question: str
    context: str
    response: str
    model_name: str
    started_at: datetime | None = None
    evaluator_count: int = 0


    evaluator_names: list[str] = field(default_factory=list)
    findings: list[dict[str, Any]] = field(default_factory=list)
    metrics: dict[str, Any] = field(default_factory=dict)

    overall_risk: str = "UNKNOWN"
    governance_decision: str = "UNKNOWN"
    overall_quality_score: float | None = None

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable audit representation."""
        return {
            "request_id": self.request_id,
            "timestamp": self.timestamp.isoformat(),
            "started_at": (
                self.started_at.isoformat()
                if self.started_at is not None
                else None
            ),
            "evaluator_count": self.evaluator_count,
            "question": self.question,
            "context": self.context,
            "response": self.response,
            "model_name": self.model_name,
            "evaluator_names": list(self.evaluator_names),
            "findings": deepcopy(self.findings),
            "metrics": deepcopy(self.metrics),
            "overall_risk": self.overall_risk,
            "governance_decision": self.governance_decision,
            "overall_quality_score": self.overall_quality_score,
        }