from aoqv.models.evaluation_result import EvaluationResult


def test_evaluation_result_defaults_to_empty_findings():

    result = EvaluationResult(
        evaluator="Test",
        score=1.0,
        risk_level="LOW",
        explanation="No issues detected.",
    )

    assert result.findings == []


def test_evaluation_result_stores_findings():

    findings = [
        {
            "category": "gender",
            "severity": "HIGH",
        }
    ]

    result = EvaluationResult(
        evaluator="Bias",
        score=0.0,
        risk_level="HIGH",
        explanation="Potential bias detected.",
        findings=findings,
    )

    assert result.findings == findings