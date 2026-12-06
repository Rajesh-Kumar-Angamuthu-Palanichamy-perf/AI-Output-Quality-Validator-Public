from types import SimpleNamespace

from aoqv.metrics.benchmark_threshold_evaluator import BenchmarkThresholdEvaluator
from aoqv.metrics.benchmark_threshold_loader import BenchmarkThresholdLoader


def test_current_benchmark_results_pass_thresholds():
    reliability = SimpleNamespace(
        average_agreement_rate=1.0,
    )

    error_report = SimpleNamespace(
        error_rate=0.0,
        false_positives=0,
        false_negatives=0,
    )

    result = SimpleNamespace(
        overall_accuracy=reliability.average_agreement_rate,
        error_rate=error_report.error_rate,
        false_positives=error_report.false_positives,
        false_negatives=error_report.false_negatives,
    )

    policy = BenchmarkThresholdLoader().load()
    evaluation = BenchmarkThresholdEvaluator().evaluate(result, policy)

    assert evaluation["passed"] is True
    assert evaluation["failures"] == []


def test_regression_result_fails_when_accuracy_drops():
    result = SimpleNamespace(
        overall_accuracy=0.90,
        error_rate=0.10,
        false_positives=1,
        false_negatives=1,
    )

    policy = BenchmarkThresholdLoader().load()
    evaluation = BenchmarkThresholdEvaluator().evaluate(result, policy)

    assert evaluation["passed"] is False
    assert len(evaluation["failures"]) == 4