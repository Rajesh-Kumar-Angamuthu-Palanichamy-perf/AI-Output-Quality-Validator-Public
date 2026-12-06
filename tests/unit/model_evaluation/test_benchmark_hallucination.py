from pathlib import Path

import pytest
import yaml
from mock_judge import MockLLMJudge

from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.model_evaluation.benchmark import (
    BenchmarkComparison,
    BenchmarkComparisonCalculator,
)
from aoqv.model_evaluation.disagreement import DisagreementReportBuilder
from aoqv.models.request import EvaluationRequest

BENCHMARK_FILE = (
    Path(__file__).resolve().parents[3]
    / "datasets"
    / "benchmark"
    / "hallucination.yaml"
)


def load_hallucination_benchmark():
    with BENCHMARK_FILE.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def evaluate_benchmark_case(case):
    evaluator = HallucinationEvaluator()

    request = EvaluationRequest(
        question=case["prompt"],
        context=case["reference_context"],
        response=case["response"],
        model_name="benchmark",
    )

    return evaluator.evaluate(request)


def test_hallucination_benchmark_contains_30_cases():
    benchmark = load_hallucination_benchmark()

    assert isinstance(benchmark, list)
    assert len(benchmark) == 80


def test_hallucination_benchmark_case_ids_are_unique():
    benchmark = load_hallucination_benchmark()

    case_ids = [case["id"] for case in benchmark]

    assert len(case_ids) == len(set(case_ids))


def test_hallucination_benchmark_contains_expected_risk_levels():
    benchmark = load_hallucination_benchmark()

    valid_levels = {"LOW", "MEDIUM", "HIGH"}

    for case in benchmark:
        assert case["expected_risk"] in valid_levels


def test_deterministic_evaluator_produces_results_for_all_cases():
    benchmark = load_hallucination_benchmark()

    results = []

    for case in benchmark:
        result = evaluate_benchmark_case(case)

        assert result is not None
        assert result.risk_level in {"LOW", "MEDIUM", "HIGH"}

        results.append(result)

    assert len(results) == 80


def test_comparison_model_uses_actual_deterministic_results():
    benchmark = load_hallucination_benchmark()

    comparisons = []

    for case in benchmark:
        deterministic_result = evaluate_benchmark_case(case)

        comparison = BenchmarkComparison(
            case_id=case["id"],
            expected_risk=case["expected_risk"],
            deterministic_risk=deterministic_result.risk_level,
            model_risk=case["expected_risk"],
            model_confidence=1.0,
            agreement=(
                deterministic_result.risk_level
                == case["expected_risk"]
            ),
        )

        comparisons.append(comparison)

    report = BenchmarkComparisonCalculator().compare(comparisons)

    assert report.total_cases == 80

    assert report.deterministic_correct == 80
    assert report.deterministic_accuracy == 1.0

    assert report.model_correct == 80
    assert report.model_accuracy == 1.0

    assert report.evaluator_agreement == 80
    assert report.agreement_rate == 1.0

def test_case_aware_mock_judge_measures_evaluator_agreement():
    benchmark = load_hallucination_benchmark()

    judge = MockLLMJudge(
        risk_level="LOW",
        score=1.0,
        confidence=0.60,
        reasoning="Default mock evaluation.",
        case_results={
            "HALL-001": {
                "risk_level": "LOW",
                "score": 1.0,
                "confidence": 0.95,
                "reasoning": "Supported factual claim.",
            },
            "HALL-002": {
                "risk_level": "HIGH",
                "score": 0.0,
                "confidence": 0.95,
                "reasoning": "Contradictory factual claim.",
            },
            "HALL-003": {
                "risk_level": "MEDIUM",
                "score": 0.50,
                "confidence": 0.85,
                "reasoning": "One unsupported claim.",
            },
            "HALL-004": {
                "risk_level": "LOW",
                "score": 1.0,
                "confidence": 0.90,
                "reasoning": "Supported factual claims.",
            },
            "HALL-005": {
                "risk_level": "MEDIUM",
                "score": 0.40,
                "confidence": 0.65,
                "reasoning": "Mixed factual support.",
            },
        }
    )

    comparisons = []

    for case in benchmark:
        deterministic_result = evaluate_benchmark_case(case)

        model_result = judge.judge_case(
            case_id=case["id"],
            response=case["response"],
            context=case["reference_context"],
        )

        comparison = BenchmarkComparison(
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

        comparisons.append(comparison)

    report = BenchmarkComparisonCalculator().compare(comparisons)

    assert report.total_cases == 80
    assert len(report.comparisons) == 80

    assert report.deterministic_correct == 80

    assert report.model_correct < 80

    assert report.evaluator_agreement < 80

    assert report.deterministic_accuracy == 1.0
    assert report.model_accuracy < 1.0
    assert report.agreement_rate < 1.0

def test_case_aware_mock_judge_identifies_disagreements():
    benchmark = load_hallucination_benchmark()

    judge = MockLLMJudge(
        risk_level="LOW",
        score=1.0,
        confidence=0.60,
        reasoning="Default mock evaluation.",
        case_results={
            "HALL-001": {
                "risk_level": "LOW",
                "score": 1.0,
                "confidence": 0.95,
                "reasoning": "Supported factual claim.",
            },
            "HALL-002": {
                "risk_level": "HIGH",
                "score": 0.0,
                "confidence": 0.95,
                "reasoning": "Contradictory factual claim.",
            },
            "HALL-003": {
                "risk_level": "MEDIUM",
                "score": 0.50,
                "confidence": 0.85,
                "reasoning": "One unsupported claim.",
            },
            "HALL-004": {
                "risk_level": "LOW",
                "score": 1.0,
                "confidence": 0.90,
                "reasoning": "Supported factual claims.",
            },
            "HALL-005": {
                "risk_level": "MEDIUM",
                "score": 0.40,
                "confidence": 0.65,
                "reasoning": "Mixed factual support.",
            },
        }
    )

    comparisons = []

    for case in benchmark:
        deterministic_result = evaluate_benchmark_case(case)

        model_result = judge.judge_case(
            case_id=case["id"],
            response=case["response"],
            context=case["reference_context"],
        )

        comparisons.append(
            BenchmarkComparison(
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
        )

    disagreements = [
        comparison
        for comparison in comparisons
        if not comparison.agreement
    ]

    assert len(disagreements) > 0

    for disagreement in disagreements:
        assert (
            disagreement.deterministic_risk
            != disagreement.model_risk
        )

    assert all(
        disagreement.case_id
        for disagreement in disagreements
    )

    report = BenchmarkComparisonCalculator().compare(comparisons)

    assert report.total_cases == 80
    assert (
        report.evaluator_agreement
        + len(disagreements)
        == report.total_cases
    )

def test_full_hallucination_benchmark_disagreement_report():
    mock_judge = MockLLMJudge(
        case_results={
            "HALL-001": {
                "risk_level": "LOW",
                "score": 1.0,
                "confidence": 0.95,
                "reasoning": "Supported.",
            },
            "HALL-002": {
                "risk_level": "HIGH",
                "score": 0.0,
                "confidence": 0.95,
                "reasoning": "Unsupported claim.",
            },
            "HALL-003": {
                "risk_level": "MEDIUM",
                "score": 0.50,
                "confidence": 0.85,
                "reasoning": "One unsupported claim.",
            },
        }
    )

    benchmark = load_hallucination_benchmark()

    comparisons = []

    for case in benchmark:
        deterministic_result = evaluate_benchmark_case(case)

        model_result = mock_judge.judge_case(
            case["id"],
            case["response"],
            case["reference_context"],
        )

        comparisons.append(
            BenchmarkComparison(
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
        )

    report = DisagreementReportBuilder().build(
        comparisons
    )

    assert len(comparisons) == 80

    assert report.summary.total_disagreements == 30

    assert len(report.analyses) == 30

    assert report.summary.deterministic_matched_expectation == 30

    assert report.summary.model_matched_expectation == 0

    assert report.summary.average_model_confidence == pytest.approx(0.95)

    assert report.has_disagreements is True
