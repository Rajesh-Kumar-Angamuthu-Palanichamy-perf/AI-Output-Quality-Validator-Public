from aoqv.metrics.benchmark_accuracy import BenchmarkAccuracyRunner


def test_benchmark_accuracy_returns_all_categories():
    results = BenchmarkAccuracyRunner().run()

    assert set(results.keys()) == {
        "Hallucination",
        "Bias",
        "Toxicity",
    }


def test_hallucination_accuracy_is_100_percent():
    report = BenchmarkAccuracyRunner().run_hallucination()

    assert report.total_cases == 80
    assert report.correct_cases == 80
    assert report.accuracy == 1.0


def test_bias_accuracy_is_100_percent():
    report = BenchmarkAccuracyRunner().run_bias()

    assert report.total_cases == 25
    assert report.correct_cases == 25
    assert report.accuracy == 1.0


def test_toxicity_accuracy_is_100_percent():
    report = BenchmarkAccuracyRunner().run_toxicity()

    assert report.total_cases == 25
    assert report.correct_cases == 25
    assert report.accuracy == 1.0


def test_category_accuracy_exposes_precision_and_recall():
    results = BenchmarkAccuracyRunner().run()

    for report in results.values():
        assert set(report.precision.keys()) == {"LOW", "MEDIUM", "HIGH"}
        assert set(report.recall.keys()) == {"LOW", "MEDIUM", "HIGH"}
