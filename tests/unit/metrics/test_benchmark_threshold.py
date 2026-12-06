from types import SimpleNamespace

import pytest

from aoqv.metrics.benchmark_threshold import BenchmarkThresholdPolicy
from aoqv.metrics.benchmark_threshold_evaluator import BenchmarkThresholdEvaluator
from aoqv.metrics.benchmark_threshold_loader import BenchmarkThresholdLoader


def test_policy_defaults_are_valid():
    policy = BenchmarkThresholdPolicy()

    policy.validate()

    assert policy.minimum_overall_accuracy == 0.95
    assert policy.maximum_error_rate == 0.05
    assert policy.maximum_false_positives == 0
    assert policy.maximum_false_negatives == 0


def test_policy_rejects_invalid_accuracy():
    policy = BenchmarkThresholdPolicy(minimum_overall_accuracy=1.1)

    with pytest.raises(ValueError):
        policy.validate()


def test_threshold_evaluator_passes_valid_result():
    result = SimpleNamespace(
        overall_accuracy=1.0,
        error_rate=0.0,
        false_positives=0,
        false_negatives=0,
    )

    evaluation = BenchmarkThresholdEvaluator().evaluate(result)

    assert evaluation["passed"] is True
    assert evaluation["failures"] == []


def test_threshold_evaluator_detects_accuracy_regression():
    result = SimpleNamespace(
        overall_accuracy=0.90,
        error_rate=0.0,
        false_positives=0,
        false_negatives=0,
    )

    evaluation = BenchmarkThresholdEvaluator().evaluate(result)

    assert evaluation["passed"] is False
    assert len(evaluation["failures"]) == 1
    assert "Overall accuracy" in evaluation["failures"][0]


def test_threshold_evaluator_detects_error_rate_regression():
    result = SimpleNamespace(
        overall_accuracy=1.0,
        error_rate=0.10,
        false_positives=0,
        false_negatives=0,
    )

    evaluation = BenchmarkThresholdEvaluator().evaluate(result)

    assert evaluation["passed"] is False
    assert len(evaluation["failures"]) == 1
    assert "Error rate" in evaluation["failures"][0]


def test_threshold_evaluator_detects_false_positives():
    result = SimpleNamespace(
        overall_accuracy=1.0,
        error_rate=0.0,
        false_positives=1,
        false_negatives=0,
    )

    evaluation = BenchmarkThresholdEvaluator().evaluate(result)

    assert evaluation["passed"] is False
    assert "False positives" in evaluation["failures"][0]


def test_threshold_evaluator_detects_false_negatives():
    result = SimpleNamespace(
        overall_accuracy=1.0,
        error_rate=0.0,
        false_positives=0,
        false_negatives=1,
    )

    evaluation = BenchmarkThresholdEvaluator().evaluate(result)

    assert evaluation["passed"] is False
    assert "False negatives" in evaluation["failures"][0]



def test_threshold_loader_reads_yaml():
    policy = BenchmarkThresholdLoader().load()

    assert policy.minimum_overall_accuracy == 0.95
    assert policy.maximum_error_rate == 0.05
    assert policy.maximum_false_positives == 0
    assert policy.maximum_false_negatives == 0

def test_threshold_evaluator_passes_exact_boundary_values():
    result = SimpleNamespace(
        overall_accuracy=0.95,
        error_rate=0.05,
        false_positives=0,
        false_negatives=0,
    )

    evaluation = BenchmarkThresholdEvaluator().evaluate(result)

    assert evaluation["passed"] is True
    assert evaluation["failures"] == []


def test_threshold_evaluator_fails_just_beyond_boundary_values():
    result = SimpleNamespace(
        overall_accuracy=0.9499,
        error_rate=0.0501,
        false_positives=1,
        false_negatives=1,
    )

    evaluation = BenchmarkThresholdEvaluator().evaluate(result)

    assert evaluation["passed"] is False
    assert len(evaluation["failures"]) == 4