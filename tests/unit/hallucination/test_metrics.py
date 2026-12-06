from types import SimpleNamespace

from aoqv.hallucination.metrics import (
    HallucinationMetrics,
    HallucinationScore,
)


def test_hallucination_score_calculates_rate():
    score = HallucinationScore(
        grounding_score=0.75,
        unsupported_claims=1,
        total_claims=4,
    )

    assert score.grounding_score == 0.75
    assert score.unsupported_claims == 1
    assert score.total_claims == 4
    assert score.hallucination_rate == 0.25


def test_hallucination_score_with_zero_claims():
    score = HallucinationScore(
        grounding_score=0.0,
        unsupported_claims=0,
        total_claims=0,
    )

    assert score.hallucination_rate == 0.0


def test_support_rate_all_claims_supported():
    claims = [
        SimpleNamespace(supported=True),
        SimpleNamespace(supported=True),
        SimpleNamespace(supported=True),
    ]

    metric = HallucinationMetrics().calculate_support_rate(
        claims
    )

    assert metric.name == "hallucination_support_rate"
    assert metric.value == 1.0
    assert metric.unit == "ratio"
    assert metric.evaluator == "Hallucination"


def test_support_rate_partial_support():
    claims = [
        SimpleNamespace(supported=True),
        SimpleNamespace(supported=True),
        SimpleNamespace(supported=False),
        SimpleNamespace(supported=False),
    ]

    metric = HallucinationMetrics().calculate_support_rate(
        claims
    )

    assert metric.value == 0.5


def test_support_rate_no_claims():
    metric = HallucinationMetrics().calculate_support_rate(
        []
    )

    assert metric.value == 1.0


def test_support_rate_all_claims_unsupported():
    claims = [
        SimpleNamespace(supported=False),
        SimpleNamespace(supported=False),
    ]

    metric = HallucinationMetrics().calculate_support_rate(
        claims
    )

    assert metric.value == 0.0


def test_calculate_hallucination_score():
    claims = [
        SimpleNamespace(supported=True),
        SimpleNamespace(supported=True),
        SimpleNamespace(supported=False),
        SimpleNamespace(supported=False),
    ]

    result = HallucinationMetrics().calculate(
        claims
    )

    assert isinstance(
        result,
        HallucinationScore,
    )

    assert result.grounding_score == 0.5
    assert result.unsupported_claims == 2
    assert result.total_claims == 4
    assert result.hallucination_rate == 0.5


def test_calculate_all_claims_supported():
    claims = [
        SimpleNamespace(supported=True),
        SimpleNamespace(supported=True),
    ]

    result = HallucinationMetrics().calculate(
        claims
    )

    assert result.grounding_score == 1.0
    assert result.unsupported_claims == 0
    assert result.total_claims == 2
    assert result.hallucination_rate == 0.0


def test_calculate_all_claims_unsupported():
    claims = [
        SimpleNamespace(supported=False),
        SimpleNamespace(supported=False),
    ]

    result = HallucinationMetrics().calculate(
        claims
    )

    assert result.grounding_score == 0.0
    assert result.unsupported_claims == 2
    assert result.total_claims == 2
    assert result.hallucination_rate == 1.0


def test_missing_supported_attribute_is_treated_as_unsupported():
    claims = [
        SimpleNamespace(supported=True),
        SimpleNamespace(),
    ]

    metric = HallucinationMetrics().calculate_support_rate(
        claims
    )

    assert metric.value == 0.5