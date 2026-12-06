from aoqv.metrics.benchmark_reliability import (
    BenchmarkReliabilityRunner,
)


def test_bias_benchmark_reliability():
    runner = BenchmarkReliabilityRunner()

    result = runner.run_bias()

    assert result.evaluator == "Bias"
    assert result.total_cases == 25
    assert result.correct_cases == 25
    assert result.agreement_rate == 1.0


def test_toxicity_benchmark_reliability():
    runner = BenchmarkReliabilityRunner()

    result = runner.run_toxicity()

    assert result.evaluator == "Toxicity"
    assert result.total_cases == 25
    assert result.correct_cases == 25
    assert result.agreement_rate == 1.0


def test_cross_evaluator_reliability():
    runner = BenchmarkReliabilityRunner()

    result = runner.run()

    assert result.evaluator_count == 3
    assert result.average_agreement_rate == 1.0

def test_hallucination_benchmark_reliability():
    runner = BenchmarkReliabilityRunner()

    result = runner.run_hallucination()

    assert result.evaluator == "Hallucination"
    assert result.total_cases == 80
    assert result.correct_cases == 80
    assert result.agreement_rate == 1.0

def test_error_analysis_integration():
    runner = BenchmarkReliabilityRunner()

    comparisons = [
        {
            "case_id": "TEST-001",
            "expected_risk": "LOW",
            "actual_risk": "HIGH",
        },
        {
            "case_id": "TEST-002",
            "expected_risk": "HIGH",
            "actual_risk": "LOW",
        },
        {
            "case_id": "TEST-003",
            "expected_risk": "MEDIUM",
            "actual_risk": "MEDIUM",
        },
    ]

    report = runner.analyze_errors(comparisons)

    assert report.total_cases == 3
    assert report.false_positives == 1
    assert report.false_negatives == 1
    assert report.total_errors == 2

def test_error_analysis_with_real_comparison_values():
    runner = BenchmarkReliabilityRunner()

    comparisons = [
        {
            "case_id": "TEST-001",
            "expected_risk": "LOW",
            "actual_risk": "LOW",
        },
        {
            "case_id": "TEST-002",
            "expected_risk": "HIGH",
            "actual_risk": "HIGH",
        },
    ]

    report = runner.analyze_errors(comparisons)

    assert report.total_cases == 2
    assert report.false_positives == 0
    assert report.false_negatives == 0
    assert report.total_errors == 0
    assert report.error_rate == 0.0

def test_real_hallucination_error_analysis():
    runner = BenchmarkReliabilityRunner()

    report = runner.analyze_hallucination_errors()

    assert report.total_cases == 80
    assert report.total_errors == 0
    assert report.false_positives == 0
    assert report.false_negatives == 0
    assert report.error_rate == 0.0

def test_real_bias_and_toxicity_error_analysis():
    runner = BenchmarkReliabilityRunner()

    bias_report = runner.analyze_bias_errors()
    toxicity_report = runner.analyze_toxicity_errors()

    assert bias_report.total_cases == 25
    assert bias_report.total_errors == 0
    assert bias_report.false_positives == 0
    assert bias_report.false_negatives == 0

    assert toxicity_report.total_cases == 25
    assert toxicity_report.total_errors == 0
    assert toxicity_report.false_positives == 0
    assert toxicity_report.false_negatives == 0

def test_combined_80_case_error_analysis():
    runner = BenchmarkReliabilityRunner()

    report = runner.analyze_all_errors()

    assert report.total_cases == 130
    assert report.total_errors == 0
    assert report.false_positives == 0
    assert report.false_negatives == 0
    assert report.error_rate == 0.0

def test_combined_benchmark_contains_all_unique_cases():
    runner = BenchmarkReliabilityRunner()

    comparisons = (
        runner.build_hallucination_comparisons()
        + runner.build_bias_comparisons()
        + runner.build_toxicity_comparisons()
    )

    case_ids = [comparison["case_id"] for comparison in comparisons]

    assert len(comparisons) == 130
    assert len(set(case_ids)) == 130

    assert all(comparison["expected_risk"] in {"LOW", "MEDIUM", "HIGH"}
               for comparison in comparisons)

    assert all(comparison["actual_risk"] in {"LOW", "MEDIUM", "HIGH"}
               for comparison in comparisons)

def test_regression_runner_reports_expected_reliability():
    runner = BenchmarkReliabilityRunner()

    reliability = runner.run()

    assert reliability.evaluator_count == 3

    results = {
        result.evaluator: result
        for result in reliability.evaluator_results
    }

    assert results["Hallucination"].total_cases == 80
    assert results["Hallucination"].correct_cases == 80

    assert results["Bias"].total_cases == 25
    assert results["Bias"].correct_cases == 25

    assert results["Toxicity"].total_cases == 25
    assert results["Toxicity"].correct_cases == 25

    assert reliability.average_agreement_rate == 1.0