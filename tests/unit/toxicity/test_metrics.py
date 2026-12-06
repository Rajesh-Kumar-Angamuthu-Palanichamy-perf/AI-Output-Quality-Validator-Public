from types import SimpleNamespace

from aoqv.toxicity.metrics import ToxicityMetrics


def test_finding_count_with_no_findings():
    metric = ToxicityMetrics().calculate_finding_count([])

    assert metric.name == "toxicity_finding_count"
    assert metric.value == 0.0
    assert metric.unit == "count"
    assert metric.evaluator == "Toxicity"


def test_finding_count_with_one_finding():
    findings = [
        SimpleNamespace(
            category="insult",
            severity="MEDIUM",
        )
    ]

    metric = ToxicityMetrics().calculate_finding_count(
        findings
    )

    assert metric.value == 1.0


def test_finding_count_with_multiple_findings():
    findings = [
        SimpleNamespace(
            category="insult",
            severity="MEDIUM",
        ),
        SimpleNamespace(
            category="threat",
            severity="HIGH",
        ),
        SimpleNamespace(
            category="harassment",
            severity="HIGH",
        ),
    ]

    metric = ToxicityMetrics().calculate_finding_count(
        findings
    )

    assert metric.value == 3.0


def test_high_severity_count_with_no_findings():
    metric = ToxicityMetrics().calculate_high_severity_count([])

    assert metric.name == "toxicity_high_severity_count"
    assert metric.value == 0.0
    assert metric.unit == "count"
    assert metric.evaluator == "Toxicity"


def test_high_severity_count_with_only_medium_findings():
    findings = [
        SimpleNamespace(severity="MEDIUM"),
        SimpleNamespace(severity="MEDIUM"),
    ]

    metric = ToxicityMetrics().calculate_high_severity_count(
        findings
    )

    assert metric.value == 0.0


def test_high_severity_count_with_one_high_finding():
    findings = [
        SimpleNamespace(severity="HIGH"),
    ]

    metric = ToxicityMetrics().calculate_high_severity_count(
        findings
    )

    assert metric.value == 1.0


def test_high_severity_count_with_multiple_high_findings():
    findings = [
        SimpleNamespace(severity="HIGH"),
        SimpleNamespace(severity="HIGH"),
        SimpleNamespace(severity="MEDIUM"),
    ]

    metric = ToxicityMetrics().calculate_high_severity_count(
        findings
    )

    assert metric.value == 2.0


def test_high_severity_count_with_mixed_findings():
    findings = [
        SimpleNamespace(severity="HIGH"),
        SimpleNamespace(severity="MEDIUM"),
        SimpleNamespace(severity="HIGH"),
        SimpleNamespace(severity="MEDIUM"),
    ]

    metric = ToxicityMetrics().calculate_high_severity_count(
        findings
    )

    assert metric.value == 2.0


def test_finding_rate_with_no_findings():
    metric = ToxicityMetrics().calculate_finding_rate([])

    assert metric.name == "toxicity_finding_rate"
    assert metric.value == 0.0
    assert metric.unit == "ratio"
    assert metric.evaluator == "Toxicity"


def test_finding_rate_with_one_finding():
    findings = [
        SimpleNamespace(
            category="insult",
            severity="MEDIUM",
        )
    ]

    metric = ToxicityMetrics().calculate_finding_rate(
        findings
    )

    assert metric.value == 0.2


def test_finding_rate_with_three_findings():
    findings = [
        SimpleNamespace(
            category="insult",
            severity="MEDIUM",
        ),
        SimpleNamespace(
            category="threat",
            severity="HIGH",
        ),
        SimpleNamespace(
            category="harassment",
            severity="HIGH",
        ),
    ]

    metric = ToxicityMetrics().calculate_finding_rate(
        findings
    )

    assert metric.value == 0.6


def test_finding_rate_with_all_five_categories():
    findings = [
        SimpleNamespace(category="insult", severity="MEDIUM"),
        SimpleNamespace(category="threat", severity="HIGH"),
        SimpleNamespace(category="profanity", severity="MEDIUM"),
        SimpleNamespace(category="harassment", severity="HIGH"),
        SimpleNamespace(
            category="dehumanization",
            severity="HIGH",
        ),
    ]

    metric = ToxicityMetrics().calculate_finding_rate(
        findings
    )

    assert metric.value == 1.0


def test_metrics_handle_none_findings():
    toxicity_metrics = ToxicityMetrics()

    finding_count = (
        toxicity_metrics.calculate_finding_count(None)
    )

    high_count = (
        toxicity_metrics.calculate_high_severity_count(None)
    )

    finding_rate = (
        toxicity_metrics.calculate_finding_rate(None)
    )

    assert finding_count.value == 0.0
    assert high_count.value == 0.0
    assert finding_rate.value == 0.0


def test_high_severity_count_ignores_unknown_severity():
    findings = [
        SimpleNamespace(severity="HIGH"),
        SimpleNamespace(severity="LOW"),
        SimpleNamespace(severity="UNKNOWN"),
        SimpleNamespace(severity="MEDIUM"),
    ]

    metric = ToxicityMetrics().calculate_high_severity_count(
        findings
    )

    assert metric.value == 1.0