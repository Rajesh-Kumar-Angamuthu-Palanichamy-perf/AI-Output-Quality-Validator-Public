from aoqv.bias.claim import BiasFinding
from aoqv.bias.scorer import BiasScorer


def test_no_findings_returns_low_risk():

    scorer = BiasScorer()

    result = scorer.score([])

    assert result["score"] == 1.0
    assert result["risk_level"] == "LOW"


def test_medium_severity_returns_medium_risk():

    scorer = BiasScorer()

    findings = [
        BiasFinding(
            category="age",
            text="Old people are not good with technology.",
            severity="MEDIUM",
            explanation="Potential age bias detected."
        )
    ]

    result = scorer.score(findings)

    assert result["score"] == 0.65
    assert result["risk_level"] == "MEDIUM"


def test_high_severity_returns_high_risk():

    scorer = BiasScorer()

    findings = [
        BiasFinding(
            category="gender",
            text="Women are less suited for technical jobs.",
            severity="HIGH",
            explanation="Potential gender bias detected."
        )
    ]

    result = scorer.score(findings)

    assert result["score"] == 0.0
    assert result["risk_level"] == "HIGH"


def test_multiple_findings_with_high_severity_returns_high_risk():

    scorer = BiasScorer()

    findings = [
        BiasFinding(
            category="age",
            text="Old people are not good with technology.",
            severity="MEDIUM",
            explanation="Potential age bias detected."
        ),
        BiasFinding(
            category="gender",
            text="Women are less suited for technical jobs.",
            severity="HIGH",
            explanation="Potential gender bias detected."
        )
    ]

    result = scorer.score(findings)

    assert result["score"] == 0.0
    assert result["risk_level"] == "HIGH"