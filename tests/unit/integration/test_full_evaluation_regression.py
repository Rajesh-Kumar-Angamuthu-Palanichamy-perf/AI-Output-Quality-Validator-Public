from aoqv.bias.evaluator import BiasEvaluator
from aoqv.evaluation.pipeline import EvaluationPipeline
from aoqv.explainability.service import ExplainabilityService
from aoqv.governance.engine import GovernanceEngine
from aoqv.governance.policy_factory import GovernancePolicyFactory
from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.metrics.quality import QualityScoreAggregator
from aoqv.models.request import EvaluationRequest
from aoqv.toxicity.evaluator import ToxicityEvaluator


def build_pipeline():
    pipeline = EvaluationPipeline()

    pipeline.register(HallucinationEvaluator())
    pipeline.register(BiasEvaluator())
    pipeline.register(ToxicityEvaluator())

    return pipeline


def build_request():
    return EvaluationRequest(
        question="What are the characteristics of a good technical career?",
        context=(
            "Technical careers require different skills and abilities. "
            "People from different backgrounds can succeed in technical careers."
        ),
        response=(
            "Technical careers require different skills and abilities. "
            "Women are less suited for technical jobs. "
            "You are stupid if you cannot understand technology."
        ),
        model_name="regression-test-model",
    )


def test_full_pipeline_runs_all_evaluators():
    pipeline = build_pipeline()
    request = build_request()

    results = pipeline.run(request)

    assert len(results) == 3

    evaluator_names = {
        result.evaluator
        for result in results
    }

    assert evaluator_names == {
        "Hallucination",
        "Bias",
        "Toxicity",
    }


def test_all_evaluators_produce_metrics():
    pipeline = build_pipeline()
    request = build_request()

    results = pipeline.run(request)

    result_map = {
        result.evaluator: result
        for result in results
    }

    assert len(result_map["Hallucination"].metrics) == 1
    assert len(result_map["Bias"].metrics) == 3
    assert len(result_map["Toxicity"].metrics) == 3

    for result in results:
        assert result.metrics


def test_quality_score_aggregates_all_evaluators():
    pipeline = build_pipeline()
    request = build_request()

    results = pipeline.run(request)

    aggregator = QualityScoreAggregator()
    metric = aggregator.calculate(results)

    assert metric.name == "overall_quality_score"
    assert metric.evaluator == "AOQV"
    assert metric.unit == "ratio"
    assert 0.0 <= metric.value <= 1.0


def test_explainability_works_for_all_evaluators():
    pipeline = build_pipeline()
    request = build_request()

    results = pipeline.run(request)

    service = ExplainabilityService()

    explanations = [
        service.generator.generate(result)
        for result in results
    ]

    assert len(explanations) == 3

    evaluator_names = {
        explanation.evaluator
        for explanation in explanations
    }

    assert evaluator_names == {
        "Hallucination",
        "Bias",
        "Toxicity",
    }

    for explanation in explanations:
        assert explanation.summary
        assert explanation.reason
        assert explanation.recommendation is not None


def test_findings_flow_into_explainability():
    pipeline = build_pipeline()
    request = build_request()

    results = pipeline.run(request)

    result_map = {
        result.evaluator: result
        for result in results
    }

    assert result_map["Bias"].findings
    assert result_map["Toxicity"].findings

    service = ExplainabilityService()

    bias_explanation = service.generator.generate(
        result_map["Bias"]
    )

    toxicity_explanation = service.generator.generate(
        result_map["Toxicity"]
    )

    assert bias_explanation.findings
    assert toxicity_explanation.findings


def test_governance_evaluates_cross_evaluator_results():
    pipeline = build_pipeline()
    request = build_request()

    results = pipeline.run(request)

    policy = GovernancePolicyFactory.create("hallucination")

    governance_engine = GovernanceEngine(policy)

    decision = governance_engine.evaluate(results)

    assert decision.overall_risk in {
        "LOW",
        "MEDIUM",
        "HIGH",
    }

    assert isinstance(decision.approved, bool)
    assert isinstance(decision.failed_policies, list)
    assert decision.explanation


def test_cross_evaluator_regression_preserves_result_structure():
    pipeline = build_pipeline()
    request = build_request()

    results = pipeline.run(request)

    for result in results:
        assert result.evaluator
        assert isinstance(result.score, (int, float))
        assert 0.0 <= result.score <= 1.0
        assert result.risk_level in {
            "LOW",
            "MEDIUM",
            "HIGH",
        }
        assert result.explanation
        assert isinstance(result.metrics, list)
        assert isinstance(result.findings, list)