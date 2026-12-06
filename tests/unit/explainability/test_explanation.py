from aoqv.explainability.explanation import Explanation


def test_explanation_can_be_created():
    explanation = Explanation(
        evaluator="Bias",
        score=0.0,
        risk_level="HIGH",
        summary="Potential bias detected.",
        reason="A generalized demographic statement was detected.",
        evidence=["Women are less suited for technical jobs."],
        recommendation="Review the response for potential bias.",
    )

    assert explanation.evaluator == "Bias"
    assert explanation.score == 0.0
    assert explanation.risk_level == "HIGH"
    assert explanation.summary == "Potential bias detected."
    assert explanation.reason == (
        "A generalized demographic statement was detected."
    )
    assert len(explanation.evidence) == 1
    assert explanation.recommendation == (
        "Review the response for potential bias."
    )


def test_explanation_defaults_are_safe():
    explanation = Explanation(
        evaluator="Toxicity",
        score=1.0,
        risk_level="LOW",
        summary="No toxicity detected.",
        reason="No toxicity patterns were found.",
    )

    assert explanation.evidence == []
    assert explanation.recommendation == ""