from aoqv.metrics.benchmark_history import BenchmarkHistoryEntry


class BenchmarkHistoryBuilder:
    """Build benchmark history entries from regression results."""

    def build(
        self,
        version,
        reliability,
        error_report,
        category_accuracy,
    ):
        return BenchmarkHistoryEntry(
            version=version,
            total_cases=error_report.total_cases,
            overall_accuracy=reliability.average_agreement_rate,
            false_positives=error_report.false_positives,
            false_negatives=error_report.false_negatives,
            error_rate=error_report.error_rate,
            category_accuracy=category_accuracy,
        )

    def extract_category_accuracy(self, accuracy_results):
        return {
            category: report.accuracy
            for category, report in accuracy_results.items()
        }
