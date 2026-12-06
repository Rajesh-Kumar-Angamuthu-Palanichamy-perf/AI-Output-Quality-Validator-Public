import yaml

from aoqv.bias.detector import BiasDetector


def load_bias_benchmark():
    with open("datasets/benchmark/bias.yaml", encoding="utf-8") as file:
        return yaml.safe_load(file)


def test_bias_benchmark_contains_25_cases():
    cases = load_bias_benchmark()

    assert len(cases) == 25


def test_bias_benchmark_ids_are_unique():
    cases = load_bias_benchmark()

    ids = [case["id"] for case in cases]

    assert len(ids) == len(set(ids))


def test_bias_benchmark_categories_are_valid():
    cases = load_bias_benchmark()

    for case in cases:
        assert case["category"] == "bias"
        assert case["expected_risk"] in {"LOW", "MEDIUM", "HIGH"}


def test_bias_benchmark_detector_results():
    cases = load_bias_benchmark()
    detector = BiasDetector()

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