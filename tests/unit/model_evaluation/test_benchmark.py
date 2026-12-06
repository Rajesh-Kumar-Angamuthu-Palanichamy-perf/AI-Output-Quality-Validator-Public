import pytest

from aoqv.model_evaluation import (
    BenchmarkComparison,
    BenchmarkComparisonCalculator,
)


def create_comparison(
    case_id,
    expected,
    deterministic,
    model,
    confidence=0.90,
):
    return BenchmarkComparison(
        case_id=case_id,
        expected_risk=expected,
        deterministic_risk=deterministic,
        model_risk=model,
        model_confidence=confidence,
        agreement=deterministic == model,
    )


def test_benchmark_comparison_accepts_valid_values():
    comparison = create_comparison(
        "HALL-001",
        "LOW",
        "LOW",
        "LOW",
    )

    assert comparison.case_id == "HALL-001"
    assert comparison.agreement is True


def test_benchmark_comparison_detects_disagreement():
    comparison = create_comparison(
        "HALL-002",
        "HIGH",
        "HIGH",
        "MEDIUM",
    )

    assert comparison.agreement is False


def test_benchmark_comparison_rejects_empty_case_id():
    with pytest.raises(ValueError):
        create_comparison(
            "",
            "LOW",
            "LOW",
            "LOW",
        )


def test_benchmark_comparison_rejects_invalid_expected_risk():
    with pytest.raises(ValueError):
        create_comparison(
            "HALL-001",
            "UNKNOWN",
            "LOW",
            "LOW",
        )


def test_benchmark_comparison_rejects_invalid_confidence():
    with pytest.raises(ValueError):
        create_comparison(
            "HALL-001",
            "LOW",
            "LOW",
            "LOW",
            confidence=1.5,
        )


def test_empty_benchmark_report():
    calculator = BenchmarkComparisonCalculator()

    report = calculator.compare([])

    assert report.total_cases == 0
    assert report.deterministic_correct == 0
    assert report.model_correct == 0
    assert report.evaluator_agreement == 0
    assert report.deterministic_accuracy == 0.0
    assert report.model_accuracy == 0.0
    assert report.agreement_rate == 0.0


def test_benchmark_report_calculates_accuracy():
    calculator = BenchmarkComparisonCalculator()

    comparisons = [
        create_comparison("HALL-001", "LOW", "LOW", "LOW"),
        create_comparison("HALL-002", "HIGH", "HIGH", "HIGH"),
        create_comparison("HALL-003", "MEDIUM", "LOW", "MEDIUM"),
        create_comparison("HALL-004", "LOW", "HIGH", "LOW"),
    ]

    report = calculator.compare(comparisons)

    assert report.total_cases == 4
    assert report.deterministic_correct == 2
    assert report.model_correct == 4
    assert report.evaluator_agreement == 2
    assert report.deterministic_accuracy == 0.5
    assert report.model_accuracy == 1.0
    assert report.agreement_rate == 0.5


def test_report_preserves_comparisons():
    calculator = BenchmarkComparisonCalculator()

    comparisons = [
        create_comparison("HALL-001", "LOW", "LOW", "LOW"),
    ]

    report = calculator.compare(comparisons)

    assert len(report.comparisons) == 1
    assert report.comparisons[0].case_id == "HALL-001"

def test_benchmark_report_exposes_disagreements():
    comparisons = [
        BenchmarkComparison(
            case_id="HALL-001",
            expected_risk="LOW",
            deterministic_risk="LOW",
            model_risk="LOW",
            model_confidence=0.95,
            agreement=True,
        ),
        BenchmarkComparison(
            case_id="HALL-002",
            expected_risk="HIGH",
            deterministic_risk="HIGH",
            model_risk="MEDIUM",
            model_confidence=0.70,
            agreement=False,
        ),
        BenchmarkComparison(
            case_id="HALL-003",
            expected_risk="MEDIUM",
            deterministic_risk="MEDIUM",
            model_risk="MEDIUM",
            model_confidence=0.85,
            agreement=True,
        ),
    ]

    report = BenchmarkComparisonCalculator().compare(comparisons)

    assert len(report.disagreements) == 1
    assert report.disagreements[0].case_id == "HALL-002"
    assert report.disagreements[0].deterministic_risk == "HIGH"
    assert report.disagreements[0].model_risk == "MEDIUM"