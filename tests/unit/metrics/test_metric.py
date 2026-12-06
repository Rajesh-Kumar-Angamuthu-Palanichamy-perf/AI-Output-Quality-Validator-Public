import pytest

from aoqv.metrics.metric import EvaluationMetric


def test_evaluation_metric_creation():
    metric = EvaluationMetric(
        name="test_metric",
        value=0.95,
        unit="ratio",
        description="Test metric.",
        evaluator="Test",
    )

    assert metric.name == "test_metric"
    assert metric.value == 0.95
    assert metric.unit == "ratio"
    assert metric.description == "Test metric."
    assert metric.evaluator == "Test"


def test_evaluation_metric_allows_count_values_greater_than_one():
    metric = EvaluationMetric(
        name="finding_count",
        value=5,
        unit="count",
        description="Number of findings.",
        evaluator="Bias",
    )

    assert metric.value == 5


def test_evaluation_metric_rejects_empty_name():
    with pytest.raises(ValueError):
        EvaluationMetric(
            name="",
            value=1.0,
            unit="ratio",
            description="Test metric.",
            evaluator="Test",
        )


def test_evaluation_metric_rejects_empty_unit():
    with pytest.raises(ValueError):
        EvaluationMetric(
            name="test_metric",
            value=1.0,
            unit="",
            description="Test metric.",
            evaluator="Test",
        )


def test_evaluation_metric_rejects_empty_evaluator():
    with pytest.raises(ValueError):
        EvaluationMetric(
            name="test_metric",
            value=1.0,
            unit="ratio",
            description="Test metric.",
            evaluator="",
        )


def test_evaluation_metric_rejects_empty_description():
    with pytest.raises(ValueError):
        EvaluationMetric(
            name="test_metric",
            value=1.0,
            unit="ratio",
            description="",
            evaluator="Test",
        )


def test_evaluation_metric_rejects_non_numeric_value():
    with pytest.raises(TypeError):
        EvaluationMetric(
            name="test_metric",
            value="high",
            unit="ratio",
            description="Test metric.",
            evaluator="Test",
        )