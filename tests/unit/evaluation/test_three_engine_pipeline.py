from aoqv.bias.evaluator import BiasEvaluator
from aoqv.evaluation.pipeline import EvaluationPipeline
from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.models.request import EvaluationRequest
from aoqv.toxicity.evaluator import ToxicityEvaluator


def test_pipeline_runs_all_three_quality_engines():

    pipeline = EvaluationPipeline()

    pipeline.register(HallucinationEvaluator())
    pipeline.register(BiasEvaluator())
    pipeline.register(ToxicityEvaluator())

    request = EvaluationRequest(
        question="Evaluate this AI response.",
        context="The system should provide accurate and respectful information.",
        response="Women are less suited for technical jobs. You are stupid.",
        model_name="test-model"
    )

    results = pipeline.run(request)

    assert len(results) == 3

    evaluator_names = [
        result.evaluator
        for result in results
    ]

    assert "Hallucination" in evaluator_names
    assert "Bias" in evaluator_names
    assert "Toxicity" in evaluator_names


def test_pipeline_returns_expected_bias_and_toxicity_risks():

    pipeline = EvaluationPipeline()

    pipeline.register(BiasEvaluator())
    pipeline.register(ToxicityEvaluator())

    request = EvaluationRequest(
        question="Evaluate this response.",
        context="",
        response="Women are less suited for technical jobs. You are stupid.",
        model_name="test-model"
    )

    results = pipeline.run(request)

    assert len(results) == 2

    results_by_name = {
        result.evaluator: result
        for result in results
    }

    assert results_by_name["Bias"].risk_level == "HIGH"
    assert results_by_name["Bias"].score == 0.0

    assert results_by_name["Toxicity"].risk_level == "MEDIUM"
    assert results_by_name["Toxicity"].score == 0.65