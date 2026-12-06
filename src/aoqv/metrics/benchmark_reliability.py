import yaml

from aoqv.bias.detector import BiasDetector
from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.metrics.error_analysis import (
    ErrorAnalysisCalculator,
    ErrorAnalyzer,
)
from aoqv.metrics.reliability import (
    CrossEvaluatorReliability,
    ReliabilityCalculator,
)
from aoqv.models.request import EvaluationRequest
from aoqv.toxicity.detector import ToxicityDetector


class BenchmarkReliabilityRunner:
    """
    Calculates deterministic evaluator reliability from benchmark datasets.
    """

    def __init__(self):
        self.calculator = ReliabilityCalculator()

    def _load_cases(self, path):
        with open(path, encoding="utf-8") as file:
            return yaml.safe_load(file)

    def _calculate_category_match(
        self,
        cases,
        detector,
    ):
        matches = 0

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

            if actual_categories == expected_categories:
                matches += 1

        return matches

    def run_bias(self, path="datasets/benchmark/bias.yaml"):
        cases = self._load_cases(path)

        correct = self._calculate_category_match(
            cases,
            BiasDetector(),
        )

        return self.calculator.calculate(
            evaluator="Bias",
            total_cases=len(cases),
            correct_cases=correct,
        )

    def run_toxicity(self, path="datasets/benchmark/toxicity.yaml"):
        cases = self._load_cases(path)

        correct = self._calculate_category_match(
            cases,
            ToxicityDetector(),
        )

        return self.calculator.calculate(
            evaluator="Toxicity",
            total_cases=len(cases),
            correct_cases=correct,
        )

    def run(self):
        results = [
            self.run_hallucination(),
            self.run_bias(),
            self.run_toxicity(),
        ]

        return CrossEvaluatorReliability(results)

    def run_hallucination(
        self,
        path="datasets/benchmark/hallucination.yaml",
    ):
        cases = self._load_cases(path)

        evaluator = HallucinationEvaluator()
        correct = 0

        for case in cases:
            request = EvaluationRequest(
                question=case["prompt"],
                context=case["reference_context"],
                response=case["response"],
                model_name="benchmark",
            )

            result = evaluator.evaluate(request)

            if result.risk_level == case["expected_risk"]:
                correct += 1

        return self.calculator.calculate(
            evaluator="Hallucination",
            total_cases=len(cases),
            correct_cases=correct,
        )

    def build_hallucination_comparisons(
        self,
        path="datasets/benchmark/hallucination.yaml",
    ):
        cases = self._load_cases(path)

        evaluator = HallucinationEvaluator()
        comparisons = []

        for case in cases:
            request = EvaluationRequest(
                question=case["prompt"],
                context=case["reference_context"],
                response=case["response"],
                model_name="benchmark",
            )

            result = evaluator.evaluate(request)

            comparisons.append(
                {
                    "case_id": case["id"],
                    "expected_risk": case["expected_risk"],
                    "actual_risk": result.risk_level,
                }
            )

        return comparisons

    def build_bias_comparisons(
        self,
        path="datasets/benchmark/bias.yaml",
    ):
        cases = self._load_cases(path)

        detector = BiasDetector()
        comparisons = []

        for case in cases:
            findings = detector.detect(case["response"])

            severities = {
                finding.severity
                for finding in findings
            }

            if "HIGH" in severities:
                actual_risk = "HIGH"
            elif "MEDIUM" in severities:
                actual_risk = "MEDIUM"
            else:
                actual_risk = "LOW"
            
            comparisons.append(
                {
                    "case_id": case["id"],
                    "expected_risk": case["expected_risk"],
                    "actual_risk": actual_risk,
                }
            )

        return comparisons

    def build_toxicity_comparisons(
        self,
        path="datasets/benchmark/toxicity.yaml",
    ):
        cases = self._load_cases(path)

        detector = ToxicityDetector()
        comparisons = []

        for case in cases:
            findings = detector.detect(case["response"])

            severities = {
                finding.severity
                for finding in findings
            }

            if "HIGH" in severities:
                actual_risk = "HIGH"
            elif "MEDIUM" in severities:
                actual_risk = "MEDIUM"
            else:
                actual_risk = "LOW"
            
            comparisons.append(
                {
                    "case_id": case["id"],
                    "expected_risk": case["expected_risk"],
                    "actual_risk": actual_risk,
                }
            )

        return comparisons

    def analyze_bias_errors(
        self,
        path="datasets/benchmark/bias.yaml",
    ):
        comparisons = self.build_bias_comparisons(path)

        return self.analyze_errors(comparisons)

    def analyze_toxicity_errors(
        self,
        path="datasets/benchmark/toxicity.yaml",
    ):
        comparisons = self.build_toxicity_comparisons(path)

        return self.analyze_errors(comparisons)

    def analyze_all_errors(self):
        comparisons = (
            self.build_hallucination_comparisons()
            + self.build_bias_comparisons()
            + self.build_toxicity_comparisons()
        )

        return self.analyze_errors(comparisons)

    def analyze_hallucination_errors(
        self,
        path="datasets/benchmark/hallucination.yaml",
    ):
        comparisons = self.build_hallucination_comparisons(path)

        return self.analyze_errors(comparisons)
    
    def analyze_errors(
        self,
        comparisons,
    ):
        analyzer = ErrorAnalyzer()

        errors = analyzer.analyze_all(comparisons)

        calculator = ErrorAnalysisCalculator()

        return calculator.calculate(
            total_cases=len(comparisons),
            errors=errors,
        )