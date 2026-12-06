from aoqv.metrics.metric import EvaluationMetric


class BiasMetrics:
    """
    Calculates standardized metrics for bias evaluation.
    """

    TOTAL_CATEGORIES = 5

    def calculate_finding_count(self, findings):
        """
        Count total bias findings.
        """

        count = len(findings or [])

        return EvaluationMetric(
            name="bias_finding_count",
            value=float(count),
            unit="count",
            description=(
                "Total number of potential bias findings "
                "detected in the response."
            ),
            evaluator="Bias",
        )

    def calculate_high_severity_count(self, findings):
        """
        Count HIGH severity bias findings.
        """

        high_count = sum(
            1
            for finding in (findings or [])
            if getattr(finding, "severity", "") == "HIGH"
        )

        return EvaluationMetric(
            name="bias_high_severity_count",
            value=float(high_count),
            unit="count",
            description=(
                "Number of HIGH severity bias findings "
                "detected in the response."
            ),
            evaluator="Bias",
        )

    def calculate_finding_rate(self, findings):
        """
        Calculate the proportion of bias categories
        represented by detected findings.
        """

        finding_count = len(findings or [])

        finding_rate = (
            finding_count / self.TOTAL_CATEGORIES
        )

        return EvaluationMetric(
            name="bias_finding_rate",
            value=finding_rate,
            unit="ratio",
            description=(
                "Proportion of supported bias categories "
                "represented by detected findings."
            ),
            evaluator="Bias",
        )