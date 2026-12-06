from dataclasses import dataclass


@dataclass
class JudgeScore:
    """
    Represents the score and confidence assigned by a model-assisted judge.
    """

    score: float
    confidence: float
    risk_level: str

    def __post_init__(self):
        if not isinstance(self.score, (int, float)):
            raise TypeError("Score must be numeric.")

        if not isinstance(self.confidence, (int, float)):
            raise TypeError("Confidence must be numeric.")

        if not 0.0 <= self.score <= 1.0:
            raise ValueError("Score must be between 0.0 and 1.0.")

        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Confidence must be between 0.0 and 1.0.")

        if self.risk_level not in {"LOW", "MEDIUM", "HIGH"}:
            raise ValueError(
                "Risk level must be one of: LOW, MEDIUM, HIGH."
            )


class JudgeScoreInterpreter:
    """
    Interprets model-generated scores and confidence.

    The interpreter does not make governance decisions. It only
    normalizes and categorizes the model's evaluation.
    """

    HIGH_CONFIDENCE_THRESHOLD = 0.80
    MEDIUM_CONFIDENCE_THRESHOLD = 0.60

    def interpret(
        self,
        score: float,
        confidence: float,
        risk_level: str,
    ) -> JudgeScore:
        normalized_risk = risk_level.upper()

        return JudgeScore(
            score=float(score),
            confidence=float(confidence),
            risk_level=normalized_risk,
        )

    def confidence_level(self, confidence: float) -> str:
        if not 0.0 <= confidence <= 1.0:
            raise ValueError("Confidence must be between 0.0 and 1.0.")

        if confidence >= self.HIGH_CONFIDENCE_THRESHOLD:
            return "HIGH"

        if confidence >= self.MEDIUM_CONFIDENCE_THRESHOLD:
            return "MEDIUM"

        return "LOW"