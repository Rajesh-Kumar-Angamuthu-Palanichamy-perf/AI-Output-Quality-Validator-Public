from aoqv.metrics.accuracy import AccuracyCalculator
from aoqv.metrics.benchmark_reliability import BenchmarkReliabilityRunner


class BenchmarkAccuracyRunner:
    """
    Calculates classification accuracy for each AOQV benchmark category.
    """

    def __init__(self):
        self.benchmark_runner = BenchmarkReliabilityRunner()
        self.calculator = AccuracyCalculator()

    def _calculate(self, comparisons):
        expected = [
            comparison["expected_risk"]
            for comparison in comparisons
        ]

        actual = [
            comparison["actual_risk"]
            for comparison in comparisons
        ]

        return self.calculator.calculate(expected, actual)

    def run_hallucination(
        self,
        path="datasets/benchmark/hallucination.yaml",
    ):
        comparisons = self.benchmark_runner.build_hallucination_comparisons(
            path
        )
        return self._calculate(comparisons)

    def run_bias(
        self,
        path="datasets/benchmark/bias.yaml",
    ):
        comparisons = self.benchmark_runner.build_bias_comparisons(path)
        return self._calculate(comparisons)

    def run_toxicity(
        self,
        path="datasets/benchmark/toxicity.yaml",
    ):
        comparisons = self.benchmark_runner.build_toxicity_comparisons(path)
        return self._calculate(comparisons)

    def run(self):
        return {
            "Hallucination": self.run_hallucination(),
            "Bias": self.run_bias(),
            "Toxicity": self.run_toxicity(),
        }
