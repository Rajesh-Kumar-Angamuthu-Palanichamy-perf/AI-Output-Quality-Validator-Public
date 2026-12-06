from aoqv.explainability.governance_explanation import (
    GovernanceExplanation,
)


class GovernanceExplanationGenerator:
    """
    Generates deterministic explanations for governance decisions.
    """

    def generate(self, decision) -> GovernanceExplanation:

        approved = bool(
            getattr(decision, "approved", False)
        )

        overall_risk = getattr(
            decision,
            "overall_risk",
            "HIGH",
        )

        failed_policies = list(
            getattr(decision, "failed_policies", [])
            or []
        )

        reason = getattr(
            decision,
            "explanation",
            "",
        )

        if not reason:
            reason = (
                f"Overall risk is {overall_risk}."
            )

        if approved:
            summary = (
                f"Response approved with overall risk level "
                f"{overall_risk}."
            )
        else:
            summary = (
                f"Response rejected because overall risk level "
                f"{overall_risk} exceeds the allowed governance policy."
            )

        recommendations = []

        if approved:
            recommendations.append(
                "Response may proceed under the current governance policy."
            )
        else:
            for policy in failed_policies:
                recommendations.append(
                    f"Review and remediate issues associated with "
                    f"the '{policy}' policy."
                )

            recommendations.append(
                "Re-evaluate the response after remediation."
            )

        return GovernanceExplanation(
            approved=approved,
            overall_risk=overall_risk,
            summary=summary,
            reason=reason,
            failed_policies=failed_policies,
            recommendations=recommendations,
        )