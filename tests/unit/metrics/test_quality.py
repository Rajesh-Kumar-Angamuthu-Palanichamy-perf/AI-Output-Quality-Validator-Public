from types import SimpleNamespace

import pytest

from aoqv.metrics.quality import QualityScoreAggregator


def make_result(evaluator, score):
    return SimpleNamespace(
        evaluator=evaluator,
        score=score,
    )


def test_quality_score_with_all_evaluators():
    results = [
        make_result("Hallucination", 1.0),
        make_result("Bias", 0.65),
        make_result("Toxicity", 1.0),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert metric.name == "overall_quality_score"
    assert metric.unit == "ratio"
    assert metric.evaluator == "AOQV"

    assert metric.value == pytest.approx(0.895)


def test_quality_score_with_two_evaluators():
    results = [
        make_result("Hallucination", 1.0),
        make_result("Bias", 0.5),
    ]

    metric = QualityScoreAggregator().calculate(results)

    expected = (
        (1.0 * 0.40) +
        (0.5 * 0.30)
    ) / (0.40 + 0.30)

    assert metric.value == pytest.approx(expected)


def test_quality_score_ignores_unknown_evaluator():
    results = [
        make_result("Hallucination", 1.0),
        make_result("Unknown", 0.0),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert metric.value == pytest.approx(1.0)


def test_quality_score_with_no_results():
    metric = QualityScoreAggregator().calculate([])

    assert metric.name == "overall_quality_score"
    assert metric.value == 0.0
    assert metric.unit == "ratio"
    assert metric.evaluator == "AOQV"


def test_quality_score_with_all_zero_scores():
    results = [
        make_result("Hallucination", 0.0),
        make_result("Bias", 0.0),
        make_result("Toxicity", 0.0),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert metric.value == 0.0


def test_quality_score_with_all_perfect_scores():
    results = [
        make_result("Hallucination", 1.0),
        make_result("Bias", 1.0),
        make_result("Toxicity", 1.0),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert metric.value == 1.0


def test_quality_score_with_custom_weights():
    results = [
        make_result("Hallucination", 1.0),
        make_result("Bias", 0.0),
        make_result("Toxicity", 0.0),
    ]

    aggregator = QualityScoreAggregator(
        weights={
            "Hallucination": 0.80,
            "Bias": 0.10,
            "Toxicity": 0.10,
        }
    )

    metric = aggregator.calculate(results)

    assert metric.value == pytest.approx(0.80)


def test_quality_score_with_only_hallucination():
    results = [
        make_result("Hallucination", 0.75),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert metric.value == pytest.approx(0.75)


def test_quality_score_with_only_bias():
    results = [
        make_result("Bias", 0.65),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert metric.value == pytest.approx(0.65)


def test_quality_score_with_only_toxicity():
    results = [
        make_result("Toxicity", 0.50),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert metric.value == pytest.approx(0.50)


def test_quality_score_with_duplicate_evaluator_results():
    results = [
        make_result("Hallucination", 1.0),
        make_result("Hallucination", 0.0),
        make_result("Bias", 1.0),
        make_result("Toxicity", 1.0),
    ]

    metric = QualityScoreAggregator().calculate(results)

    # Each result currently contributes according to its evaluator weight.
    expected = (
        (1.0 * 0.40)
        + (0.0 * 0.40)
        + (1.0 * 0.30)
        + (1.0 * 0.30)
    ) / (0.40 + 0.40 + 0.30 + 0.30)

    assert metric.value == pytest.approx(expected)


def test_quality_score_with_zero_weights():
    results = [
        make_result("Hallucination", 1.0),
        make_result("Bias", 0.5),
    ]

    aggregator = QualityScoreAggregator(
        weights={
            "Hallucination": 0.0,
            "Bias": 0.0,
            "Toxicity": 0.0,
        }
    )

    metric = aggregator.calculate(results)

    assert metric.value == 0.0


def test_quality_score_ignores_results_with_missing_evaluator():
    results = [
        SimpleNamespace(
            score=1.0
        ),
        make_result("Bias", 0.5),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert metric.value == pytest.approx(0.5)


def test_quality_score_ignores_results_with_missing_score():
    results = [
        SimpleNamespace(
            evaluator="Hallucination"
        ),
        make_result("Bias", 0.5),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert metric.value == pytest.approx(0.5)


def test_quality_score_preserves_numeric_score():
    results = [
        make_result("Hallucination", 0.85),
        make_result("Bias", 0.75),
        make_result("Toxicity", 0.95),
    ]

    metric = QualityScoreAggregator().calculate(results)

    assert isinstance(metric.value, float)
    assert 0.0 <= metric.value <= 1.0