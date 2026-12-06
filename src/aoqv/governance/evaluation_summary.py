from dataclasses import dataclass

from aoqv.models.evaluation_result import EvaluationResult


@dataclass
class GovernanceEvaluationSummary:
    results: list[EvaluationResult]

    @property
    def highest_risk(self) -> str:

        risk_order = {
            "LOW": 1,
            "MEDIUM": 2,
            "HIGH": 3
        }

        if not self.results:
            return "LOW"

        return max(
            self.results,
            key=lambda result: risk_order.get(
                result.risk_level,
                3
            )
        ).risk_level