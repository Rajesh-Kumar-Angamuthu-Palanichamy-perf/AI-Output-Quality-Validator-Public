from types import SimpleNamespace

from aoqv.dashboard.data_builder import DashboardDataBuilder


def test_dashboard_data_builder_preserves_findings():

    explanation = SimpleNamespace(
        evaluator="Bias",
        score=0.0,
        risk_level="HIGH",
        summary="High bias risk detected.",
        reason="Potential gender bias detected.",
        recommendation="Review and remediate the response.",
        findings=[
            {
                "category": "gender",
                "severity": "HIGH",
                "text": "Women are less suited for technical jobs.",
                "explanation": "Potential gender bias detected.",
            }
        ],
    )

    governance = SimpleNamespace(
        failed_policies=["hallucination"],
        summary="Response rejected.",
        reason="Overall risk is HIGH.",
    )

    report = SimpleNamespace(
        evaluator_explanations=[explanation],
        governance_explanation=governance,
        approved=False,
        overall_risk="HIGH",
        recommendations=[
            "Review and remediate the response."
        ],
    )

    data = DashboardDataBuilder().build(report)

    assert len(data.evaluator_results) == 1

    result = data.evaluator_results[0]

    assert result.evaluator == "Bias"
    assert len(result.findings) == 1
    assert result.findings[0]["category"] == "gender"


def test_dashboard_data_builder_handles_missing_findings():

    explanation = SimpleNamespace(
        evaluator="Bias",
        score=1.0,
        risk_level="LOW",
        summary="No significant bias risk detected.",
        reason="No potential bias detected.",
        recommendation="No immediate action required.",
    )

    governance = SimpleNamespace(
        failed_policies=[],
        summary="Response approved.",
        reason="Overall risk is LOW.",
    )

    report = SimpleNamespace(
        evaluator_explanations=[explanation],
        governance_explanation=governance,
        approved=True,
        overall_risk="LOW",
        recommendations=[
            "No immediate action required."
        ],
    )

    data = DashboardDataBuilder().build(report)

    result = data.evaluator_results[0]

    assert result.findings == []
    assert result.metrics == []


def test_dashboard_data_builder_preserves_metrics():

    explanation = SimpleNamespace(
        evaluator="Bias",
        score=0.0,
        risk_level="HIGH",
        summary="High bias risk detected.",
        reason="Potential bias detected.",
        recommendation="Review the response.",
        findings=[],
    )

    governance = SimpleNamespace(
        failed_policies=["bias"],
        summary="Response rejected.",
        reason="Overall risk is HIGH.",
    )

    report = SimpleNamespace(
        evaluator_explanations=[explanation],
        governance_explanation=governance,
        approved=False,
        overall_risk="HIGH",
        recommendations=[
            "Review the response."
        ],
    )

    metric = SimpleNamespace(
        name="bias_finding_count",
        value=1.0,
        unit="count",
        description="Number of bias findings.",
        evaluator="Bias",
    )

    evaluation_result = SimpleNamespace(
        evaluator="Bias",
        metrics=[metric],
    )

    data = DashboardDataBuilder().build(
        report,
        evaluation_results=[evaluation_result],
        overall_quality_score=0.70,
    )

    result = data.evaluator_results[0]

    assert len(result.metrics) == 1

    assert result.metrics[0]["name"] == "bias_finding_count"
    assert result.metrics[0]["value"] == 1.0
    assert result.metrics[0]["unit"] == "count"

    assert data.overall_quality_score == 0.70