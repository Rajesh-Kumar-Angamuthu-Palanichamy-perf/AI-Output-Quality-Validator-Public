import pytest

from aoqv.metrics.reliability import (
    CrossEvaluatorReliability,
    EvaluatorReliability,
)


def test_evaluator_reliability_creation():
    result = EvaluatorReliability(
        evaluator="Bias",
        total_cases=25,
        correct_cases=25,
        agreement_rate=1.0,
    )

    assert result.evaluator == "Bias"
    assert result.total_cases == 25
    assert result.correct_cases == 25
    assert result.agreement_rate == 1.0


def test_accuracy_percentage():
    result = EvaluatorReliability(
        evaluator="Toxicity",
        total_cases=25,
        correct_cases=24,
        agreement_rate=0.96,
    )

    assert result.accuracy_percentage == 96.0


def test_empty_evaluator_rejected():
    with pytest.raises(ValueError):
        EvaluatorReliability(
            evaluator="",
            total_cases=10,
            correct_cases=10,
            agreement_rate=1.0,
        )


def test_correct_cases_cannot_exceed_total():
    with pytest.raises(ValueError):
        EvaluatorReliability(
            evaluator="Bias",
            total_cases=10,
            correct_cases=11,
            agreement_rate=1.0,
        )


def test_invalid_agreement_rate_rejected():
    with pytest.raises(ValueError):
        EvaluatorReliability(
            evaluator="Bias",
            total_cases=10,
            correct_cases=10,
            agreement_rate=1.2,
        )


def test_cross_evaluator_count():
    results = [
        EvaluatorReliability("Hallucination", 30, 30, 1.0),
        EvaluatorReliability("Bias", 25, 25, 1.0),
        EvaluatorReliability("Toxicity", 25, 25, 1.0),
    ]

    reliability = CrossEvaluatorReliability(results)

    assert reliability.evaluator_count == 3


def test_average_agreement_rate():
    results = [
        EvaluatorReliability("Hallucination", 30, 30, 1.0),
        EvaluatorReliability("Bias", 25, 24, 0.96),
        EvaluatorReliability("Toxicity", 25, 23, 0.92),
    ]

    reliability = CrossEvaluatorReliability(results)

    assert reliability.average_agreement_rate == pytest.approx(
        (1.0 + 0.96 + 0.92) / 3
    )


def test_empty_cross_evaluator_reliability():
    reliability = CrossEvaluatorReliability([])

    assert reliability.evaluator_count == 0
    assert reliability.average_agreement_rate == 0.0

def test_reliability_calculator():
    from aoqv.metrics.reliability import ReliabilityCalculator

    calculator = ReliabilityCalculator()

    result = calculator.calculate(
        evaluator="Bias",
        total_cases=25,
        correct_cases=25,
    )

    assert result.agreement_rate == 1.0


def test_reliability_calculator_partial_accuracy():
    from aoqv.metrics.reliability import ReliabilityCalculator

    calculator = ReliabilityCalculator()

    result = calculator.calculate(
        evaluator="Toxicity",
        total_cases=25,
        correct_cases=23,
    )

    assert result.agreement_rate == 0.92
    assert result.accuracy_percentage == 92.0


def test_reliability_calculator_empty_benchmark():
    from aoqv.metrics.reliability import ReliabilityCalculator

    calculator = ReliabilityCalculator()

    result = calculator.calculate(
        evaluator="Hallucination",
        total_cases=0,
        correct_cases=0,
    )

    assert result.agreement_rate == 0.0

def test_full_benchmark_reliability():
    from aoqv.metrics.reliability import (
        CrossEvaluatorReliability,
        ReliabilityCalculator,
    )

    calculator = ReliabilityCalculator()

    results = [
        calculator.calculate(
            evaluator="Hallucination",
            total_cases=30,
            correct_cases=30,
        ),
        calculator.calculate(
            evaluator="Bias",
            total_cases=25,
            correct_cases=25,
        ),
        calculator.calculate(
            evaluator="Toxicity",
            total_cases=25,
            correct_cases=25,
        ),
    ]

    reliability = CrossEvaluatorReliability(results)

    assert reliability.evaluator_count == 3
    assert reliability.average_agreement_rate == 1.0