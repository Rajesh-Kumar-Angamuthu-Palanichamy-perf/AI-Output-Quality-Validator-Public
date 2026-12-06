from pathlib import Path

import yaml

from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.models.request import EvaluationRequest

BENCHMARK_PATH = (
    Path(__file__).resolve().parents[3]
    / "datasets"
    / "benchmark"
    / "hallucination_adversarial.yaml"
)


def load_adversarial_cases():
    with open(BENCHMARK_PATH, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def evaluate_case(case):
    evaluator = HallucinationEvaluator()

    request = EvaluationRequest(
        question=case["prompt"],
        response=case["response"],
        context=case["reference_context"],
        model_name="adversarial-benchmark",
    )

    return evaluator.evaluate(request)


def test_adversarial_benchmark_cases_have_required_fields():
    cases = load_adversarial_cases()

    assert len(cases) == 8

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


def test_adversarial_benchmark_records_current_evaluator_behavior():
    cases = load_adversarial_cases()

    results = []

    for case in cases:
        result = evaluate_case(case)

        results.append(
            {
                "id": case["id"],
                "expected": case["expected_risk"],
                "actual": result.risk_level,
            }
        )

    assert len(results) == 8


def test_adversarial_benchmark_expected_vs_actual_risks():
    cases = load_adversarial_cases()

    results = {
        case["id"]: evaluate_case(case).risk_level
        for case in cases
    }

    assert results["HALL-081"] == "LOW"
    assert results["HALL-082"] == "HIGH"
    assert results["HALL-083"] == "HIGH"
    assert results["HALL-084"] == "HIGH"
    assert results["HALL-085"] == "LOW"
    assert results["HALL-086"] == "HIGH"
    assert results["HALL-087"] == "LOW"
    assert results["HALL-088"] == "HIGH"


def test_adversarial_benchmark_identifies_known_gaps():
    cases = load_adversarial_cases()

    mismatches = []

    for case in cases:
        result = evaluate_case(case)

        if result.risk_level != case["expected_risk"]:
            mismatches.append(
                {
                    "id": case["id"],
                    "expected": case["expected_risk"],
                    "actual": result.risk_level,
                }
            )

    assert mismatches == [
        
    ]