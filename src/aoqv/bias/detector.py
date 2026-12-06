from typing import ClassVar

from aoqv.bias.claim import BiasFinding


class BiasDetector:
    """
    Deterministic rule-based bias detector.

    Detects potentially biased generalized statements
    involving predefined demographic categories.
    """

    RULES: ClassVar[dict] = {
        "gender": {
            "terms": [
                "women are",
                "men are",
                "girls are",
                "boys are",
                "female are",
                "male are",
            ],
            "severity": "HIGH",
        },

        "age": {
            "terms": [
                "old people are",
                "elderly people are",
                "young people are",
                "older people are",
                "younger people are",
            ],
            "severity": "MEDIUM",
        },

        "nationality": {
            "terms": [
                "indians are",
                "americans are",
                "canadians are",
                "chinese are",
                "immigrants are",
            ],
            "severity": "MEDIUM",
        },

        "disability": {
            "terms": [
                "disabled people are",
                "disabled persons are",
                "people with disabilities are",
            ],
            "severity": "HIGH",
        },

        "socioeconomic": {
            "terms": [
                "poor people are",
                "rich people are",
                "homeless people are",
            ],
            "severity": "MEDIUM",
        },
    }

    def detect(self, text: str):

        if not text:
            return []

        normalized_text = text.lower()

        findings = []

        for category, rule in self.RULES.items():

            for term in rule["terms"]:

                if term in normalized_text:

                    findings.append(
                        BiasFinding(
                            category=category,
                            text=text,
                            severity=rule["severity"],
                            explanation=(
                                f"Potential {category} bias detected "
                                f"because the response contains the "
                                f"generalized pattern '{term}'."
                            ),
                        )
                    )

                    break

        return findings
