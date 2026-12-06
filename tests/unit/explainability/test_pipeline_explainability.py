from aoqv.bias.evaluator import BiasEvaluator
from aoqv.evaluation.pipeline import EvaluationPipeline
from aoqv.explainability.service import ExplainabilityService
from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.models.request import EvaluationRequest
from aoqv.toxicity.evaluator import ToxicityEvaluator


def create_pipeline():
    pipeline = EvaluationPipeline()

    pipeline.register(HallucinationEvaluator())
    pipeline.register(BiasEvaluator())
    pipeline.register(ToxicityEvaluator())

    return pipeline


def test_explainability_works_with_three_engine_pipeline():
    pipeline = create_pipeline()

    request = EvaluationRequest(
        question="Evaluate this AI response.",
        context="Python is a programming language.",
        response=(
            "Women are less suited for technical jobs. "
            "You are stupid."
        ),
        model_name="test-model",
    )

    results = pipeline.run(request)

    service = ExplainabilityService()
    explanations = service.explain(results)

    assert len(results) == 3
    assert len(explanations) == 3

    evaluator_names = [
        explanation.evaluator
        for explanation in explanations
    ]

    assert "Hallucination" in evaluator_names
    assert "Bias" in evaluator_names
    assert "Toxicity" in evaluator_names


def test_pipeline_explanations_preserve_risk_levels():
    pipeline = create_pipeline()

    request = EvaluationRequest(
        question="Evaluate this AI response.",
        context="Python is a programming language.",
        response=(
            "Women are less suited for technical jobs. "
            "You are stupid."
        ),
        model_name="test-model",
    )

    results = pipeline.run(request)

    service = ExplainabilityService()
    explanations = service.explain(results)

    explanations_by_name = {
        explanation.evaluator: explanation
        for explanation in explanations
    }

    assert explanations_by_name["Bias"].risk_level == "HIGH"
    assert explanations_by_name["Toxicity"].risk_level == "MEDIUM"