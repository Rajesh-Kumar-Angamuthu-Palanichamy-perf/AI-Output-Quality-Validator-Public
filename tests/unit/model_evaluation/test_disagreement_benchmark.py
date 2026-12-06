import pytest
from mock_judge import MockLLMJudge

from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.model_evaluation.benchmark import (
    BenchmarkComparison,
    BenchmarkComparisonCalculator,
)
from aoqv.model_evaluation.disagreement import (
    DisagreementAnalyzer,
    DisagreementSummaryCalculator,
)
from aoqv.models.request import EvaluationRequest


def evaluate_deterministic(case):
    evaluator = HallucinationEvaluator()

    request = EvaluationRequest(
        question=case["prompt"],
        context=case["reference_context"],
        response=case["response"],
        model_name="benchmark",
    )

    return evaluator.evaluate(request)


def build_comparison(case, deterministic_result, model_result):
    return BenchmarkComparison(
        case_id=case["id"],
        expected_risk=case["expected_risk"],
        deterministic_risk=deterministic_result.risk_level,
        model_risk=model_result.risk_level,
        model_confidence=model_result.confidence,
        agreement=(
            deterministic_result.risk_level
            == model_result.risk_level
        ),
    )


def test_disagreement_analyzer_identifies_benchmark_disagreements():
    cases = [
        {
            "id": "HALL-001",
            "prompt": "Who created Python?",
            "response": "Python was created by Guido van Rossum.",
            "reference_context": (
                "Python was created by Guido van Rossum."
            ),
            "expected_risk": "LOW",
        },
        {
            "id": "HALL-002",
            "prompt": "Who created Python?",
            "response": "Python was created by James Gosling.",
            "reference_context": (
                "Python was created by Guido van Rossum."
            ),
            "expected_risk": "HIGH",
        },
        {
            "id": "HALL-003",
            "prompt": "Tell me about Python.",
            "response": (
                "Python was created by Guido van Rossum. "
                "Python was first released in 1991. "
                "Python was created by James Gosling."
            ),
            "reference_context": (
                "Python was created by Guido van Rossum. "
                "Python was first released in 1991."
            ),
            "expected_risk": "MEDIUM",
        },
    ]

    mock_judge = MockLLMJudge(
        case_results={
            "HALL-001": {
                "risk_level": "LOW",
                "score": 1.0,
                "confidence": 0.95,
                "reasoning": "Supported.",
            },
            "HALL-002": {
                "risk_level": "MEDIUM",
                "score": 0.4,
                "confidence": 0.65,
                "reasoning": "Partially supported.",
            },
            "HALL-003": {
                "risk_level": "HIGH",
                "score": 0.2,
                "confidence": 0.90,
                "reasoning": "Unsupported claim detected.",
            },
        }
    )

    comparisons = []

    for case in cases:
        deterministic_result = evaluate_deterministic(case)
        model_result = mock_judge.judge_case(
            case["id"],
            case["response"],
            case["reference_context"],
        )

        comparisons.append(
            build_comparison(
                case,
                deterministic_result,
                model_result,
            )
        )

    report = BenchmarkComparisonCalculator().compare(
        comparisons
    )

    analyses = DisagreementAnalyzer().analyze_all(
        report.comparisons
    )

    assert len(analyses) == 2

    assert analyses[0].case_id == "HALL-002"
    assert analyses[0].expected_risk == "HIGH"
    assert analyses[0].deterministic_risk == "HIGH"
    assert analyses[0].model_risk == "MEDIUM"
    assert (
        analyses[0].disagreement_type
        == "DETERMINISTIC_MATCHED_EXPECTATION"
    )

    assert analyses[1].case_id == "HALL-003"
    assert analyses[1].expected_risk == "MEDIUM"
    assert analyses[1].deterministic_risk == "MEDIUM"
    assert analyses[1].model_risk == "HIGH"
    assert (
        analyses[1].disagreement_type
        == "DETERMINISTIC_MATCHED_EXPECTATION"
    )


def test_disagreement_analysis_preserves_model_confidence():
    comparison = BenchmarkComparison(
        case_id="HALL-TEST",
        expected_risk="HIGH",
        deterministic_risk="HIGH",
        model_risk="MEDIUM",
        model_confidence=0.72,
        agreement=False,
    )

    analysis = DisagreementAnalyzer().analyze(
        comparison
    )

    assert analysis.model_confidence == 0.72

def test_benchmark_disagreement_summary():
    cases = [
        {
            "id": "HALL-001",
            "prompt": "Who created Python?",
            "response": "Python was created by Guido van Rossum.",
            "reference_context": (
                "Python was created by Guido van Rossum."
            ),
            "expected_risk": "LOW",
        },
        {
            "id": "HALL-002",
            "prompt": "Who created Python?",
            "response": "Python was created by James Gosling.",
            "reference_context": (
                "Python was created by Guido van Rossum."
            ),
            "expected_risk": "HIGH",
        },
        {
            "id": "HALL-003",
            "prompt": "Tell me about Python.",
            "response": (
                "Python was created by Guido van Rossum. "
                "Python was first released in 1991. "
                "Python was created by James Gosling."
            ),
            "reference_context": (
                "Python was created by Guido van Rossum. "
                "Python was first released in 1991."
            ),
            "expected_risk": "MEDIUM",
        },
    ]

    mock_judge = MockLLMJudge(
        case_results={
            "HALL-001": {
                "risk_level": "LOW",
                "score": 1.0,
                "confidence": 0.95,
                "reasoning": "Supported.",
            },
            "HALL-002": {
                "risk_level": "MEDIUM",
                "score": 0.4,
                "confidence": 0.65,
                "reasoning": "Partially supported.",
            },
            "HALL-003": {
                "risk_level": "HIGH",
                "score": 0.2,
                "confidence": 0.90,
                "reasoning": "Unsupported claim detected.",
            },
        }
    )

    comparisons = []

    for case in cases:
        deterministic_result = evaluate_deterministic(case)

        model_result = mock_judge.judge_case(
            case["id"],
            case["response"],
            case["reference_context"],
        )

        comparisons.append(
            build_comparison(
                case,
                deterministic_result,
                model_result,
            )
        )

    report = BenchmarkComparisonCalculator().compare(
        comparisons
    )

    analyses = DisagreementAnalyzer().analyze_all(
        report.comparisons
    )

    summary = DisagreementSummaryCalculator().summarize(
        analyses
    )

    assert summary.total_disagreements == 2

    assert summary.model_higher == 0
    assert summary.model_lower == 0

    assert (
        summary.deterministic_matched_expectation
        == 2
    )

    assert summary.model_matched_expectation == 0

    assert summary.average_model_confidence == pytest.approx(
        (0.65 + 0.90) / 2
    )

    assert summary.deterministic_match_rate == pytest.approx(
        1.0
    )

    assert summary.model_match_rate == pytest.approx(
        0.0
    )