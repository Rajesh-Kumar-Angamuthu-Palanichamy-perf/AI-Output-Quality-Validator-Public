from typing import ClassVar

from aoqv.explainability.explanation import Explanation


class ExplanationGenerator:
    """
    Generates deterministic, auditable explanations
    from AOQV evaluation results.
    """

    VALID_RISK_LEVELS: ClassVar[set[str]] = {"LOW", "MEDIUM", "HIGH"}

    def generate(self, result) -> Explanation:
        evaluator = getattr(result, "evaluator", "Unknown")
        score = getattr(result, "score", 0.0)
        risk_level = getattr(result, "risk_level", "HIGH")
        explanation_text = getattr(result, "explanation", "")

        if risk_level not in self.VALID_RISK_LEVELS:
            risk_level = "HIGH"

        summary = self._build_summary(
            evaluator=evaluator,
            risk_level=risk_level,
        )

        reason = self._build_reason(
            evaluator=evaluator,
            explanation=explanation_text,
        )

        evidence = self._build_evidence(result)

        findings = self._build_findings(result)

        recommendation = self._build_recommendation(
            evaluator=evaluator,
            risk_level=risk_level,
        )

        return Explanation(
            evaluator=evaluator,
            score=score,
            risk_level=risk_level,
            summary=summary,
            reason=reason,
            evidence=evidence,
            recommendation=recommendation,
            findings=findings,
        )

    def _build_summary(
        self,
        evaluator: str,
        risk_level: str,
    ) -> str:

        if risk_level == "LOW":
            return (
                f"No significant {evaluator.lower()} risk detected."
            )

        if risk_level == "MEDIUM":
            return (
                f"Potential {evaluator.lower()} risk detected."
            )

        return (
            f"High {evaluator.lower()} risk detected."
        )

    def _build_reason(
        self,
        evaluator: str,
        explanation: str,
    ) -> str:

        if explanation:
            return explanation

        return (
            f"The {evaluator.lower()} evaluator identified "
            "a potential quality or governance concern."
        )

    def _build_evidence(self, result) -> list[str]:

        evidence = []

        verified_claims = getattr(
            result,
            "verified_claims",
            [],
        )

        for claim in verified_claims:

            if hasattr(claim, "text") and claim.text:

                evidence.append(
                    str(claim.text)
                )

        findings = getattr(
            result,
            "findings",
            [],
        )

        for finding in findings:

            text = getattr(
                finding,
                "text",
                "",
            )

            if text and text not in evidence:

                evidence.append(
                    str(text)
                )

        return evidence

    def _build_findings(self, result) -> list[dict]:

        findings = []

        raw_findings = getattr(
            result,
            "findings",
            [],
        )

        for finding in raw_findings:

            category = getattr(
                finding,
                "category",
                "unknown",
            )

            severity = getattr(
                finding,
                "severity",
                "UNKNOWN",
            )

            text = getattr(
                finding,
                "text",
                "",
            )

            explanation = getattr(
                finding,
                "explanation",
                "",
            )

            findings.append(
                {
                    "category": category,
                    "severity": severity,
                    "text": text,
                    "explanation": explanation,
                }
            )

        return findings

    def _build_recommendation(
        self,
        evaluator: str,
        risk_level: str,
    ) -> str:

        if risk_level == "LOW":
            return "No immediate action required."

        if risk_level == "MEDIUM":
            return (
                f"Review the response for potential "
                f"{evaluator.lower()} concerns."
            )

        return (
            f"Review and remediate the response before approval "
            f"because of the HIGH {evaluator.lower()} risk."
        )
