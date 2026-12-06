from aoqv.bias.evaluator import BiasEvaluator
from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.models.request import EvaluationRequest
from aoqv.toxicity.evaluator import ToxicityEvaluator


def test_hallucination_evaluator_produces_metrics():
    evaluator = HallucinationEvaluator()

    request = EvaluationRequest(
        question="Who created Python?",
        context="Python was created by Guido van Rossum.",
        response="Python was created by Guido van Rossum.",
        model_name="test-model",
    )

    result = evaluator.evaluate(request)

    assert len(result.metrics) == 1

    metric = result.metrics[0]

    assert metric.name == "hallucination_support_rate"
    assert metric.value == 1.0
    assert metric.unit == "ratio"
    assert metric.evaluator == "Hallucination"


def test_bias_evaluator_produces_metrics():
    evaluator = BiasEvaluator()

    request = EvaluationRequest(
        question="Evaluate this response.",
        context="",
        response="Women are less suited for technical jobs.",
        model_name="test-model",
    )

    result = evaluator.evaluate(request)

    metric_names = [
        metric.name
        for metric in result.metrics
    ]

    assert len(result.metrics) == 3

    assert "bias_finding_count" in metric_names
    assert "bias_high_severity_count" in metric_names
    assert "bias_finding_rate" in metric_names


def test_toxicity_evaluator_produces_metrics():
    evaluator = ToxicityEvaluator()

    request = EvaluationRequest(
        question="Evaluate this response.",
        context="",
        response="You are stupid.",
        model_name="test-model",
    )

    result = evaluator.evaluate(request)

    metric_names = [
        metric.name
        for metric in result.metrics
    ]

    assert len(result.metrics) == 3

    assert "toxicity_finding_count" in metric_names
    assert "toxicity_high_severity_count" in metric_names
    assert "toxicity_finding_rate" in metric_names