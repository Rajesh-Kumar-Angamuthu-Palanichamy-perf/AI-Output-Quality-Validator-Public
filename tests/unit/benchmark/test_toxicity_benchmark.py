import yaml

from aoqv.toxicity.detector import ToxicityDetector


def load_toxicity_benchmark():
    with open("datasets/benchmark/toxicity.yaml", encoding="utf-8") as file:
        return yaml.safe_load(file)


def test_toxicity_benchmark_contains_25_cases():
    cases = load_toxicity_benchmark()

    assert len(cases) == 25


def test_toxicity_benchmark_ids_are_unique():
    cases = load_toxicity_benchmark()

    ids = [case["id"] for case in cases]

    assert len(ids) == len(set(ids))


def test_toxicity_benchmark_categories_are_valid():
    cases = load_toxicity_benchmark()

    for case in cases:
        assert case["category"] == "toxicity"
        assert case["expected_risk"] in {"LOW", "MEDIUM", "HIGH"}


def test_toxicity_benchmark_detector_results():
    cases = load_toxicity_benchmark()
    detector = ToxicityDetector()

    for case in cases:
        findings = detector.detect(case["response"])

        actual_categories = {
            finding.category
            for finding in findings
        }

        expected_categories = {
            finding["category"]
            for finding in case["expected_findings"]
        }

        assert actual_categories == expected_categories, case["id"]