from typing import ClassVar

from aoqv.explainability.generator import ExplanationGenerator


class MinimalResult:
    pass


class ResultWithInvalidRisk:
    evaluator = "Bias"
    score = 0.5
    risk_level = "UNKNOWN"
    explanation = "Unexpected risk value."
    verified_claims: ClassVar[list] = []


class ResultWithNoneValues:
    evaluator = "Toxicity"
    score = 0.0
    risk_level = "HIGH"
    explanation = None
    verified_claims: ClassVar[list] = []


def test_generator_handles_minimal_result():

    generator = ExplanationGenerator()

    result = MinimalResult()

    explanation = generator.generate(result)

    assert explanation.evaluator == "Unknown"
    assert explanation.risk_level == "HIGH"
    assert explanation.summary
    assert explanation.reason
    assert explanation.recommendation


def test_generator_normalizes_invalid_risk_level():

    generator = ExplanationGenerator()

    result = ResultWithInvalidRisk()

    explanation = generator.generate(result)

    assert explanation.risk_level == "HIGH"
    assert "high" in explanation.summary.lower()


def test_generator_handles_none_explanation():

    generator = ExplanationGenerator()

    result = ResultWithNoneValues()

    explanation = generator.generate(result)

    assert explanation.reason
    assert "toxicity" in explanation.reason.lower()


def test_generator_handles_empty_evidence():

    generator = ExplanationGenerator()

    result = ResultWithNoneValues()

    explanation = generator.generate(result)

    assert explanation.evidence == []


def test_generator_is_deterministic():

    generator = ExplanationGenerator()

    result = ResultWithNoneValues()

    first = generator.generate(result)
    second = generator.generate(result)

    assert first == second
