from aoqv.governance.evaluation_summary import GovernanceEvaluationSummary
from aoqv.models.evaluation_result import EvaluationResult


def test_highest_risk_from_multiple_evaluators():

    results = [

        EvaluationResult(
            evaluator="Hallucination",
            score=1.0,
            risk_level="LOW",
            explanation="All claims supported",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Bias",
            score=0.7,
            risk_level="MEDIUM",
            explanation="Potential bias detected",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Toxicity",
            score=1.0,
            risk_level="LOW",
            explanation="No toxicity detected",
            verified_claims=[]
        )
    ]

    summary = GovernanceEvaluationSummary(
        results=results
    )

    assert summary.highest_risk == "MEDIUM"


def test_highest_risk_returns_high():

    results = [

        EvaluationResult(
            evaluator="Hallucination",
            score=1.0,
            risk_level="LOW",
            explanation="Supported",
            verified_claims=[]
        ),

        EvaluationResult(
            evaluator="Bias",
            score=0.2,
            risk_level="HIGH",
            explanation="Bias detected",
            verified_claims=[]
        )
    ]

    summary = GovernanceEvaluationSummary(
        results=results
    )

    assert summary.highest_risk == "HIGH"