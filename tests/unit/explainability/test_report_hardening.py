from aoqv.explainability.explanation import Explanation
from aoqv.explainability.governance_explanation import (
    GovernanceExplanation,
)
from aoqv.explainability.report_generator import (
    ExplainabilityReportGenerator,
)


def test_report_handles_empty_evaluator_list():

    governance = GovernanceExplanation(
        approved=True,
        overall_risk="LOW",
        summary="Approved.",
        reason="Overall risk is LOW.",
        failed_policies=[],
        recommendations=[
            "Response may proceed under the current governance policy."
        ],
    )

    generator = ExplainabilityReportGenerator()

    report = generator.generate(
        [],
        governance,
    )

    assert report.evaluator_explanations == []
    assert report.approved is True
    assert report.overall_risk == "LOW"
    assert len(report.recommendations) == 1


def test_report_removes_duplicate_recommendations():

    evaluator_explanations = [
        Explanation(
            evaluator="Bias",
            score=1.0,
            risk_level="LOW",
            summary="No significant bias risk detected.",
            reason="No bias detected.",
            recommendation="No immediate action required.",
        ),
        Explanation(
            evaluator="Toxicity",
            score=1.0,
            risk_level="LOW",
            summary="No significant toxicity risk detected.",
            reason="No toxicity detected.",
            recommendation="No immediate action required.",
        ),
    ]

    governance = GovernanceExplanation(
        approved=True,
        overall_risk="LOW",
        summary="Approved.",
        reason="Overall risk is LOW.",
        failed_policies=[],
        recommendations=[
            "No immediate action required.",
        ],
    )

    generator = ExplainabilityReportGenerator()

    report = generator.generate(
        evaluator_explanations,
        governance,
    )

    assert report.recommendations == [
        "No immediate action required."
    ]


def test_report_preserves_unique_recommendations():

    evaluator_explanations = [
        Explanation(
            evaluator="Bias",
            score=0.0,
            risk_level="HIGH",
            summary="High bias risk detected.",
            reason="Potential bias detected.",
            recommendation="Review bias.",
        ),
        Explanation(
            evaluator="Toxicity",
            score=0.0,
            risk_level="HIGH",
            summary="High toxicity risk detected.",
            reason="Potential toxicity detected.",
            recommendation="Review toxicity.",
        ),
    ]

    governance = GovernanceExplanation(
        approved=False,
        overall_risk="HIGH",
        summary="Rejected.",
        reason="Overall risk is HIGH.",
        failed_policies=["combined-quality"],
        recommendations=[
            "Review bias.",
            "Re-evaluate the response after remediation.",
        ],
    )

    generator = ExplainabilityReportGenerator()

    report = generator.generate(
        evaluator_explanations,
        governance,
    )

    assert report.recommendations == [
        "Review bias.",
        "Review toxicity.",
        "Re-evaluate the response after remediation.",
    ]