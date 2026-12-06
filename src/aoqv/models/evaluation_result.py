from dataclasses import dataclass, field
from typing import Any

from aoqv.metrics.metric import EvaluationMetric
from aoqv.models.verified_claim import VerifiedClaim


@dataclass
class EvaluationResult:
    """
    Standardized result produced by an AOQV evaluator.

    EvaluationResult contains the evaluator's quality score,
    risk classification, explanation, evidence/findings, and
    measurable evaluation metrics.
    """

    evaluator: str
    score: float
    risk_level: str
    explanation: str

    verified_claims: list[VerifiedClaim] = field(default_factory=list)

    findings: list[Any] = field(default_factory=list)

    metrics: list[EvaluationMetric] = field(default_factory=list)