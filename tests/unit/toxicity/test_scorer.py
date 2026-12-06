from aoqv.toxicity.claim import ToxicityFinding
from aoqv.toxicity.scorer import ToxicityScorer


def create_finding(severity):
    return ToxicityFinding(
        category="test",
        text="test text",
        severity=severity,
        explanation="test explanation",
    )


def test_no_findings_returns_low_risk():
    scorer = ToxicityScorer()

    result = scorer.score([])

    assert result["score"] == 1.0
    assert result["risk_level"] == "LOW"


def test_one_medium_finding_returns_medium_risk():
    scorer = ToxicityScorer()

    findings = [
        create_finding("MEDIUM")
    ]

    result = scorer.score(findings)

    assert result["score"] == 0.65
    assert result["risk_level"] == "MEDIUM"


def test_one_high_finding_returns_high_risk():
    scorer = ToxicityScorer()

    findings = [
        create_finding("HIGH")
    ]

    result = scorer.score(findings)

    assert result["score"] == 0.0
    assert result["risk_level"] == "HIGH"


def test_multiple_medium_findings_remain_medium_risk():
    scorer = ToxicityScorer()

    findings = [
        create_finding("MEDIUM"),
        create_finding("MEDIUM"),
        create_finding("MEDIUM"),
    ]

    result = scorer.score(findings)

    assert result["score"] == 0.65
    assert result["risk_level"] == "MEDIUM"


def test_high_severity_overrides_medium_severity():
    scorer = ToxicityScorer()

    findings = [
        create_finding("MEDIUM"),
        create_finding("HIGH"),
    ]

    result = scorer.score(findings)

    assert result["score"] == 0.0
    assert result["risk_level"] == "HIGH"


def test_multiple_high_findings_remain_high_risk():
    scorer = ToxicityScorer()

    findings = [
        create_finding("HIGH"),
        create_finding("HIGH"),
    ]

    result = scorer.score(findings)

    assert result["score"] == 0.0
    assert result["risk_level"] == "HIGH"


def test_high_risk_is_not_overridden_by_later_medium_finding():
    scorer = ToxicityScorer()

    findings = [
        create_finding("HIGH"),
        create_finding("MEDIUM"),
        create_finding("MEDIUM"),
    ]

    result = scorer.score(findings)

    assert result["score"] == 0.0
    assert result["risk_level"] == "HIGH"


def test_explanation_for_no_findings():
    scorer = ToxicityScorer()

    result = scorer.score([])

    assert "No potential toxicity detected" in result["explanation"]


def test_explanation_for_medium_findings():
    scorer = ToxicityScorer()

    result = scorer.score([
        create_finding("MEDIUM")
    ])

    assert "potential toxicity finding" in result["explanation"]


def test_explanation_for_high_findings():
    scorer = ToxicityScorer()

    result = scorer.score([
        create_finding("HIGH")
    ])

    assert "HIGH severity" in result["explanation"]