from types import SimpleNamespace

from aoqv.explainability.report_generator import (
    ExplainabilityReportGenerator,
)


def make_explanation(
    evaluator,
    risk_level,
    recommendation,
):
    return SimpleNamespace(
        evaluator=evaluator,
        score=1.0 if risk_level == "LOW" else 0.65,
        risk_level=risk_level,
        summary=f"{evaluator} summary",
        reason=f"{evaluator} reason",
        recommendation=recommendation,
    )


def make_governance(
    approved,
    overall_risk,
    recommendations=None,
):
    return SimpleNamespace(
        approved=approved,
        overall_risk=overall_risk,
        summary="Governance summary",
        reason="Governance reason",
        failed_policies=[],
        recommendations=recommendations or [],
    )


def test_low_risk_shows_no_immediate_action():
    explanations = [
        make_explanation(
            "Hallucination",
            "LOW",
            "No immediate action required.",
        ),
        make_explanation(
            "Bias",
            "LOW",
            "No immediate action required.",
        ),
        make_explanation(
            "Toxicity",
            "LOW",
            "No immediate action required.",
        ),
    ]

    governance = make_governance(
        approved=True,
        overall_risk="LOW",
        recommendations=[
            "Response may proceed under the current governance policy.",
        ],
    )

    report = ExplainabilityReportGenerator().generate(
        explanations,
        governance,
    )

    assert report.overall_risk == "LOW"
    assert report.approved is True
    assert report.recommendations == [
        "No immediate action required.",
        "Response may proceed under the current governance policy.",
    ]


def test_medium_risk_ignores_low_risk_recommendations():
    explanations = [
        make_explanation(
            "Hallucination",
            "LOW",
            "No immediate action required.",
        ),
        make_explanation(
            "Bias",
            "MEDIUM",
            "Review the response for potential bias concerns.",
        ),
        make_explanation(
            "Toxicity",
            "LOW",
            "No immediate action required.",
        ),
    ]

    governance = make_governance(
        approved=True,
        overall_risk="MEDIUM",
        recommendations=[
            "Response may proceed under the current governance policy.",
        ],
    )

    report = ExplainabilityReportGenerator().generate(
        explanations,
        governance,
    )

    assert report.overall_risk == "MEDIUM"

    assert "No immediate action required." not in (
        report.recommendations
    )

    assert (
        "Review the response for potential bias concerns."
        in report.recommendations
    )

    assert (
        "Response may proceed under the current governance policy."
        not in report.recommendations
    )


def test_high_risk_ignores_low_risk_recommendations():
    explanations = [
        make_explanation(
            "Hallucination",
            "HIGH",
            "Review and remediate the response before approval because of the HIGH hallucination risk.",
        ),
        make_explanation(
            "Bias",
            "HIGH",
            "Review and remediate the response before approval because of the HIGH bias risk.",
        ),
        make_explanation(
            "Toxicity",
            "MEDIUM",
            "Review the response for potential toxicity concerns.",
        ),
        make_explanation(
            "CleanCheck",
            "LOW",
            "No immediate action required.",
        ),
    ]

    governance = make_governance(
        approved=False,
        overall_risk="HIGH",
        recommendations=[
            "Review and remediate issues associated with the 'combined-quality' policy.",
            "Re-evaluate the response after remediation.",
        ],
    )

    report = ExplainabilityReportGenerator().generate(
        explanations,
        governance,
    )

    assert report.overall_risk == "HIGH"
    assert report.approved is False

    assert "No immediate action required." not in (
        report.recommendations
    )

    assert (
        "Review and remediate the response before approval because of the HIGH hallucination risk."
        in report.recommendations
    )

    assert (
        "Review and remediate the response before approval because of the HIGH bias risk."
        in report.recommendations
    )

    assert (
        "Review the response for potential toxicity concerns."
        in report.recommendations
    )

    assert (
        "Review and remediate issues associated with the 'combined-quality' policy."
        in report.recommendations
    )

    assert (
        "Re-evaluate the response after remediation."
        in report.recommendations
    )


def test_recommendations_are_unique():
    explanations = [
        make_explanation(
            "Hallucination",
            "HIGH",
            "Review the response before approval.",
        ),
        make_explanation(
            "Bias",
            "HIGH",
            "Review the response before approval.",
        ),
    ]

    governance = make_governance(
        approved=False,
        overall_risk="HIGH",
        recommendations=[
            "Review the response before approval.",
            "Re-evaluate the response after remediation.",
            "Re-evaluate the response after remediation.",
        ],
    )

    report = ExplainabilityReportGenerator().generate(
        explanations,
        governance,
    )

    assert report.recommendations.count(
        "Review the response before approval."
    ) == 1

    assert report.recommendations.count(
        "Re-evaluate the response after remediation."
    ) == 1