from aoqv.metrics.benchmark_accuracy import BenchmarkAccuracyRunner
from aoqv.metrics.benchmark_history import BenchmarkHistoryEntry
from aoqv.metrics.benchmark_history_store import BenchmarkHistoryStore
from aoqv.metrics.benchmark_reliability import BenchmarkReliabilityRunner
from aoqv.metrics.benchmark_threshold_evaluator import BenchmarkThresholdEvaluator
from aoqv.metrics.benchmark_threshold_loader import BenchmarkThresholdLoader


def main(version=None):
    runner = BenchmarkReliabilityRunner()

    reliability = runner.run()
    error_report = runner.analyze_all_errors()

    print("AOQV Benchmark Regression")
    print("=" * 40)

    print(f"Evaluators: {reliability.evaluator_count}")
    print(
        f"Average agreement: "
        f"{reliability.average_agreement_rate * 100:.1f}%"
    )

    print()
    print("Evaluator Results")
    print("-" * 40)

    for result in reliability.evaluator_results:
        print(
            f"{result.evaluator}: "
            f"{result.correct_cases}/{result.total_cases} "
            f"({result.accuracy_percentage:.1f}%)"
        )

    print()
    print("Error Analysis")
    print("-" * 40)

    print(f"Total cases: {error_report.total_cases}")
    print(f"Total errors: {error_report.total_errors}")
    print(f"False positives: {error_report.false_positives}")
    print(f"False negatives: {error_report.false_negatives}")
    print(f"Error rate: {error_report.error_rate * 100:.1f}%")

    threshold_policy = BenchmarkThresholdLoader().load()

    threshold_result = BenchmarkThresholdEvaluator().evaluate(
    type(
        "BenchmarkResult",
        (),
        {
            "overall_accuracy": reliability.average_agreement_rate,
            "error_rate": error_report.error_rate,
            "false_positives": error_report.false_positives,
            "false_negatives": error_report.false_negatives,
        },
    )(),
    threshold_policy,
)
    print()
    print("Regression Thresholds")
    print("-" * 40)
    print(f"Threshold status: {'PASSED' if threshold_result['passed'] else 'FAILED'}")

    for failure in threshold_result["failures"]:
        print(f"- {failure}")

    if version:
        accuracy_runner = BenchmarkAccuracyRunner()
        accuracy_results = accuracy_runner.run()

        category_accuracy = {
            category: report.accuracy
            for category, report in accuracy_results.items()
        }

        entry = BenchmarkHistoryEntry(
            version=version,
            total_cases=error_report.total_cases,
            overall_accuracy=reliability.average_agreement_rate,
            false_positives=error_report.false_positives,
            false_negatives=error_report.false_negatives,
            error_rate=error_report.error_rate,
            category_accuracy=category_accuracy,
        )

        BenchmarkHistoryStore().append(entry)

        print()
        print(f"Benchmark history recorded for {version}")


if __name__ == "__main__":
    main()
