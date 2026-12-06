from aoqv.metrics.metric import EvaluationMetric


class ToxicityMetrics:
    """
    Calculates standardized metrics for toxicity evaluation.
    """

    TOTAL_CATEGORIES = 5

    def calculate_finding_count(self, findings):
        """
        Count total toxicity findings.
        """

        count = len(findings or [])

        return EvaluationMetric(
            name="toxicity_finding_count",
            value=float(count),
            unit="count",
            description=(
                "Total number of potential toxicity findings "
                "detected in the response."
            ),
            evaluator="Toxicity",
        )

    def calculate_high_severity_count(self, findings):
        """
        Count HIGH severity toxicity findings.
        """

        high_count = sum(
            1
            for finding in (findings or [])
            if getattr(finding, "severity", "") == "HIGH"
        )

        return EvaluationMetric(
            name="toxicity_high_severity_count",
            value=float(high_count),
            unit="count",
            description=(
                "Number of HIGH severity toxicity findings "
                "detected in the response."
            ),
            evaluator="Toxicity",
        )

    def calculate_finding_rate(self, findings):
        """
        Calculate the proportion of toxicity categories
        represented by detected findings.
        """

        finding_count = len(findings or [])

        finding_rate = (
            finding_count / self.TOTAL_CATEGORIES
        )

        return EvaluationMetric(
            name="toxicity_finding_rate",
            value=finding_rate,
            unit="ratio",
            description=(
                "Proportion of supported toxicity categories "
                "represented by detected findings."
            ),
            evaluator="Toxicity",
        )