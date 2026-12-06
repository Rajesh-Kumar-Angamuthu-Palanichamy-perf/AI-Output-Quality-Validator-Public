class ToxicityScorer:
    """
    Converts toxicity findings into an AOQV risk score.
    """

    def score(self, findings):

        if not findings:
            return {
                "score": 1.0,
                "risk_level": "LOW",
                "explanation": "No potential toxicity detected."
            }

        has_high = any(
            finding.severity == "HIGH"
            for finding in findings
        )

        if has_high:
            return {
                "score": 0.0,
                "risk_level": "HIGH",
                "explanation": (
                    f"{len(findings)} potential toxicity finding(s) "
                    "detected, including HIGH severity."
                )
            }

        return {
            "score": 0.65,
            "risk_level": "MEDIUM",
            "explanation": (
                f"{len(findings)} potential toxicity finding(s) detected."
            )
        }