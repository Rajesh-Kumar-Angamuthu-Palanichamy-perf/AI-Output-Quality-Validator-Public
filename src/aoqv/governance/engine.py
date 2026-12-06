from typing import ClassVar

from aoqv.governance.evaluation_summary import GovernanceEvaluationSummary
from aoqv.governance.policy import GovernancePolicy
from aoqv.governance.result import GovernanceDecision


class GovernanceEngine:

    RISK_ORDER: ClassVar[dict[str, int]] = {
        "LOW": 1,
        "MEDIUM": 2,
        "HIGH": 3,
    }

    def __init__(self, policy: GovernancePolicy):

        self.policy = policy

    def evaluate(self, results):

        summary = GovernanceEvaluationSummary(
            results=results
        )

        overall = summary.highest_risk

        if not self.policy.enabled:

            return GovernanceDecision(
                approved=True,
                overall_risk=overall,
                failed_policies=[],
                explanation=(
                    f"Governance policy '{self.policy.name}' "
                    "is disabled."
                ),
            )

        maximum_allowed = self.RISK_ORDER[
            self.policy.maximum_allowed_risk
        ]

        actual_risk = self.RISK_ORDER[overall]

        approved = actual_risk <= maximum_allowed

        failed_policies = []

        if not approved:

            failed_policies.append(
                self.policy.name
            )

        return GovernanceDecision(
            approved=approved,
            overall_risk=overall,
            failed_policies=failed_policies,
            explanation=(
                f"Overall risk is {overall}. "
                f"Maximum allowed risk is "
                f"{self.policy.maximum_allowed_risk}."
            ),
        )
