from typing import ClassVar

from aoqv.explainability.report import ExplainabilityReport


class ExplainabilityReportGenerator:
    """
    Builds a unified explainability report and creates
    risk-aware recommendations for governance decisions.
    """

    RISK_ORDER: ClassVar[dict[str, int]] = {
    "LOW": 1,
    "MEDIUM": 2,
    "HIGH": 3,
}
 
    def generate(self, evaluator_explanations, governance_explanation):
        evaluator_explanations = list(evaluator_explanations or [])

        overall_risk = getattr(
            governance_explanation,
            "overall_risk",
            "HIGH",
        )

        approved = bool(
            getattr(
                governance_explanation,
                "approved",
                False,
            )
        )

        recommendations = self._build_recommendations(
            evaluator_explanations=evaluator_explanations,
            governance_explanation=governance_explanation,
            overall_risk=overall_risk,
        )

        return ExplainabilityReport(
            evaluator_explanations=evaluator_explanations,
            governance_explanation=governance_explanation,
            overall_risk=overall_risk,
            approved=approved,
            recommendations=recommendations,
        )

    def _build_recommendations(
        self,
        evaluator_explanations,
        governance_explanation,
        overall_risk,
    ):
        """
        Build recommendations based on the overall governance risk.

        LOW:
            Show only the no-action recommendation.

        MEDIUM:
            Show recommendations from MEDIUM-risk evaluators.
            Ignore LOW-risk recommendations.

        HIGH:
            Show recommendations from HIGH and MEDIUM-risk evaluators.
            Ignore LOW-risk recommendations.
        """

        recommendations = []

        overall_risk_order = self.RISK_ORDER.get(
            overall_risk,
            self.RISK_ORDER["HIGH"],
        )

        for explanation in evaluator_explanations:
            evaluator_risk = getattr(
                explanation,
                "risk_level",
                "HIGH",
            )

            evaluator_risk_order = self.RISK_ORDER.get(
                evaluator_risk,
                self.RISK_ORDER["HIGH"],
            )

            recommendation = getattr(
                explanation,
                "recommendation",
                "",
            )

            if not recommendation:
                continue

            # LOW overall risk:
            # only allow the LOW/no-action recommendation.
            if overall_risk_order == self.RISK_ORDER["LOW"]:
                if evaluator_risk_order == self.RISK_ORDER["LOW"]:
                    self._add_unique(
                        recommendations,
                        recommendation,
                    )
                continue

            # MEDIUM overall risk:
            # ignore LOW-risk evaluator recommendations.
            if overall_risk_order == self.RISK_ORDER["MEDIUM"]:
                if evaluator_risk_order >= self.RISK_ORDER["MEDIUM"]:
                    self._add_unique(
                        recommendations,
                        recommendation,
                    )
                continue

            # HIGH overall risk:
            # include HIGH and MEDIUM recommendations only.
            if (
                overall_risk_order == self.RISK_ORDER["HIGH"]
                and evaluator_risk_order >= self.RISK_ORDER["MEDIUM"]
            ):
                    self._add_unique(
                        recommendations,
                        recommendation,
                    )

        # Governance-level recommendations
        governance_recommendations = getattr(
            governance_explanation,
            "recommendations",
            [],
        ) or []

        for recommendation in governance_recommendations:
            if not recommendation:
                continue

            # Do not add "no action" style recommendations when
            # the overall governance risk requires review/remediation.
            if overall_risk_order > self.RISK_ORDER["LOW"]:
                normalized = recommendation.lower()

                if (
                    "no immediate action" in normalized
                    or "may proceed" in normalized
                ):
                    continue

            self._add_unique(
                recommendations,
                recommendation,
            )

        # Safety fallback for a completely clean LOW-risk result.
        if (
            overall_risk_order == self.RISK_ORDER["LOW"]
            and not recommendations
        ):
            recommendations.append(
                "No immediate action required."
            )

        return recommendations

    @staticmethod
    def _add_unique(recommendations, recommendation):
        if recommendation not in recommendations:
            recommendations.append(recommendation)



