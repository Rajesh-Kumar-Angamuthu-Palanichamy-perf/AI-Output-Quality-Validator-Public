from dataclasses import dataclass

from aoqv.metrics.metric import EvaluationMetric


@dataclass
class HallucinationScore:
    """
    Represents hallucination evaluation metrics.
    """

    grounding_score: float
    unsupported_claims: int
    total_claims: int

    @property
    def hallucination_rate(self) -> float:
        if self.total_claims == 0:
            return 0.0

        return self.unsupported_claims / self.total_claims


class HallucinationMetrics:
    """
    Calculates standardized hallucination evaluation metrics.
    """

    def calculate_support_rate(self, verified_claims):
        """
        Calculate the proportion of verified claims that are supported.
        """

        if not verified_claims:
            support_rate = 1.0
        else:
            supported_claims = sum(
                1
                for claim in verified_claims
                if getattr(claim, "supported", False)
            )

            support_rate = supported_claims / len(verified_claims)

        return EvaluationMetric(
            name="hallucination_support_rate",
            value=support_rate,
            unit="ratio",
            description=(
                "Proportion of extracted claims that are "
                "supported by the supplied reference context."
            ),
            evaluator="Hallucination",
        )

    def calculate(self, verified_claims):
        """
        Calculate the traditional hallucination score.
        """

        total_claims = len(verified_claims)

        unsupported_claims = sum(
            1
            for claim in verified_claims
            if not getattr(claim, "supported", False)
        )

        if total_claims == 0:
            grounding_score = 0.0
        else:
            grounding_score = (
                (total_claims - unsupported_claims)
                / total_claims
            )

        return HallucinationScore(
            grounding_score=grounding_score,
            unsupported_claims=unsupported_claims,
            total_claims=total_claims,
        )