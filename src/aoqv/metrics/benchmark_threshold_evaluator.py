from aoqv.metrics.benchmark_threshold import BenchmarkThresholdPolicy


class BenchmarkThresholdEvaluator:
    """Evaluate benchmark results against regression thresholds."""

    def evaluate(self, result, policy=None):
        policy = policy or BenchmarkThresholdPolicy()
        policy.validate()

        failures = []

        if result.overall_accuracy < policy.minimum_overall_accuracy:
            failures.append(
                f"Overall accuracy {result.overall_accuracy:.4f} "
                f"is below minimum {policy.minimum_overall_accuracy:.4f}"
            )

        if result.error_rate > policy.maximum_error_rate:
            failures.append(
                f"Error rate {result.error_rate:.4f} "
                f"exceeds maximum {policy.maximum_error_rate:.4f}"
            )

        if result.false_positives > policy.maximum_false_positives:
            failures.append(
                f"False positives {result.false_positives} "
                f"exceed maximum {policy.maximum_false_positives}"
            )

        if result.false_negatives > policy.maximum_false_negatives:
            failures.append(
                f"False negatives {result.false_negatives} "
                f"exceed maximum {policy.maximum_false_negatives}"
            )

        return {
            "passed": not failures,
            "failures": failures,
        }