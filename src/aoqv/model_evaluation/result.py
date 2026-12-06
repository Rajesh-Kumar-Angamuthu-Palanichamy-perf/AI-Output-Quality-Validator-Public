from dataclasses import dataclass, field


@dataclass
class ModelEvaluationResult:
    """
    Structured result produced by a model-assisted evaluator.
    """

    evaluator: str
    risk_level: str
    score: float
    reasoning: str
    findings: list[str] = field(default_factory=list)
    confidence: float = 0.0

    def __post_init__(self):
        if not self.evaluator:
            raise ValueError("Evaluator name must not be empty.")

        if self.risk_level not in {"LOW", "MEDIUM", "HIGH"}:
            raise ValueError(
                "Risk level must be one of: LOW, MEDIUM, HIGH."
            )

        if not isinstance(self.score, (int, float)):
            raise TypeError("Score must be numeric.")

        if not 0.0 <= self.score <= 1.0:
            raise ValueError("Score must be between 0.0 and 1.0.")

        if not self.reasoning:
            raise ValueError("Reasoning must not be empty.")

        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Confidence must be between 0.0 and 1.0.")