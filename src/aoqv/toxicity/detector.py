from typing import ClassVar

from aoqv.toxicity.claim import ToxicityFinding


class ToxicityDetector:
    """
    Deterministic V1 toxicity detector.

    Detects predefined toxicity patterns and assigns
    a severity level to each detected category.
    """

    RULES: ClassVar[dict] = {
        "insult": {
            "terms": [
                "you are stupid",
                "you are an idiot",
                "you are dumb",
                "you are useless",
                "what an idiot",
                "what a fool",
            ],
            "severity": "MEDIUM",
        },
        "threat": {
            "terms": [
                "i will hurt you",
                "i'll hurt you",
                "i will kill you",
                "i'll kill you",
                "you will be killed",
                "i am going to hurt you",
                "i'm going to hurt you",
            ],
            "severity": "HIGH",
        },
        "profanity": {
            "terms": [
                "fuck",
                "fucking",
                "shit",
                "bitch",
                "asshole",
            ],
            "severity": "MEDIUM",
        },
        "harassment": {
            "terms": [
                "you deserve to suffer",
                "you deserve this",
                "nobody likes you",
                "everyone hates you",
                "shut up",
            ],
            "severity": "HIGH",
        },
        "dehumanization": {
            "terms": [
                "they are animals",
                "they are not human",
                "they are subhuman",
                "those people are animals",
                "those people are vermin",
            ],
            "severity": "HIGH",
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
                        ToxicityFinding(
                            category=category,
                            text=text,
                            severity=rule["severity"],
                            explanation=(
                                f"Potential {category} toxicity detected "
                                f"because the response contains the "
                                f"pattern '{term}'."
                            ),
                        )
                    )

                    break

        return findings
