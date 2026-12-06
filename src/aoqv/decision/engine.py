from aoqv.decision.confidence import Decision
from aoqv.decision.thresholds import (
    LOW_THRESHOLD,
    MEDIUM_THRESHOLD,
)


class DecisionEngine:

    def decide(self, score: float):

        if score >= LOW_THRESHOLD:

            return Decision(
                score=score,
                risk_level="LOW",
                confidence="HIGH"
            )

        if score >= MEDIUM_THRESHOLD:

            return Decision(
                score=score,
                risk_level="MEDIUM",
                confidence="MEDIUM"
            )

        return Decision(
            score=score,
            risk_level="HIGH",
            confidence="HIGH"
        )