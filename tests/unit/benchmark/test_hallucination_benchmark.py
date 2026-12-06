from pathlib import Path

import yaml

from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.models.request import EvaluationRequest

BENCHMARK_PATH = (
    Path(__file__).resolve().parents[3]
    / "datasets"
    / "benchmark"
    / "hallucination.yaml"
)


def load_benchmark_cases():
    with open(BENCHMARK_PATH, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def test_hallucination_benchmark_cases_have_required_fields():
    cases = load_benchmark_cases()

    assert len(cases) == 80

    required_fields = {
        "id",
        "category",
        "prompt",
        "response",
        "reference_context",
        "expected_risk",
        "expected_findings",
        "expected_supported_claims",
        "expected_unsupported_claims",
        "rationale",
    }

    for case in cases:
        assert required_fields.issubset(case.keys())


def test_hallucination_benchmark_cases_have_valid_ground_truth():
    cases = load_benchmark_cases()

    valid_risks = {"LOW", "MEDIUM", "HIGH"}

    for case in cases:
        assert case["category"] == "hallucination"
        assert case["expected_risk"] in valid_risks
        assert case["expected_supported_claims"] >= 0
        assert case["expected_unsupported_claims"] >= 0

        total_expected = (
            case["expected_supported_claims"]
            + case["expected_unsupported_claims"]
        )

        assert total_expected >= 0


def test_hallucination_benchmark_runs_against_current_evaluator():
    cases = load_benchmark_cases()
    evaluator = HallucinationEvaluator()

    for case in cases:
        request = EvaluationRequest(
            question=case["prompt"],
            response=case["response"],
            context=case["reference_context"],
            model_name="benchmark",
        )

        result = evaluator.evaluate(request)

        assert result.evaluator == "Hallucination"
        assert 0.0 <= result.score <= 1.0
        assert result.risk_level in {"LOW", "MEDIUM", "HIGH"}
        assert len(result.verified_claims) >= 0


def test_hallucination_benchmark_ground_truth_matches_evaluator():
    cases = load_benchmark_cases()
    evaluator = HallucinationEvaluator()

    mismatches = []

    for case in cases:
        request = EvaluationRequest(
            question=case["prompt"],
            response=case["response"],
            context=case["reference_context"],
            model_name="benchmark",
        )

        result = evaluator.evaluate(request)

        if result.risk_level != case["expected_risk"]:
            mismatches.append(
                {
                    "id": case["id"],
                    "expected": case["expected_risk"],
                    "actual": result.risk_level,
                }
            )

    assert mismatches == []