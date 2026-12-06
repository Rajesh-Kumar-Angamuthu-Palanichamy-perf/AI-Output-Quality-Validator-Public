from dataclasses import dataclass


@dataclass
class EvaluatorAgreement:
    """
    Represents agreement between two evaluators.
    """

    deterministic_risk: str
    model_risk: str
    agreement: bool
    confidence: float

    def __post_init__(self):
        valid_levels = {"LOW", "MEDIUM", "HIGH"}

        if self.deterministic_risk not in valid_levels:
            raise ValueError(
                "Deterministic risk must be one of: LOW, MEDIUM, HIGH."
            )

        if self.model_risk not in valid_levels:
            raise ValueError(
                "Model risk must be one of: LOW, MEDIUM, HIGH."
            )

        if not isinstance(self.agreement, bool):
            raise TypeError("Agreement must be a boolean.")

        if not isinstance(self.confidence, (int, float)):
            raise TypeError("Confidence must be numeric.")

        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Confidence must be between 0.0 and 1.0.")


class EvaluatorAgreementCalculator:
    """
    Calculates agreement between deterministic AOQV evaluation
    and model-assisted evaluation.
    """

    def compare(
        self,
        deterministic_risk: str,
        model_risk: str,
        model_confidence: float,
    ) -> EvaluatorAgreement:
        deterministic_risk = deterministic_risk.upper()
        model_risk = model_risk.upper()

        return EvaluatorAgreement(
            deterministic_risk=deterministic_risk,
            model_risk=model_risk,
            agreement=deterministic_risk == model_risk,
            confidence=float(model_confidence),
        )

    def agreement_rate(self, comparisons) -> float:
        """
        Calculate the proportion of evaluations where both
        evaluators assigned the same risk level.
        """

        if not comparisons:
            return 0.0

        agreements = sum(
            1
            for comparison in comparisons
            if comparison.agreement
        )

        return agreements / len(comparisons)