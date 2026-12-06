from aoqv.bias.detector import BiasDetector
from aoqv.bias.metrics import BiasMetrics
from aoqv.bias.scorer import BiasScorer
from aoqv.evaluation.base_evaluator import BaseEvaluator
from aoqv.models.evaluation_result import EvaluationResult


class BiasEvaluator(BaseEvaluator):
    """
    Evaluates an AI response for potential bias.

    The evaluator detects bias findings, converts them into
    a risk score, and produces standardized bias metrics.
    """

    def __init__(self):
        self.detector = BiasDetector()
        self.scorer = BiasScorer()
        self.metrics = BiasMetrics()

    def evaluate(self, request):
        findings = self.detector.detect(
            request.response
        )

        result = self.scorer.score(
            findings
        )

        finding_count_metric = (
            self.metrics.calculate_finding_count(findings)
        )

        high_severity_metric = (
            self.metrics.calculate_high_severity_count(findings)
        )

        finding_rate_metric = (
            self.metrics.calculate_finding_rate(findings)
        )

        return EvaluationResult(
            evaluator="Bias",
            score=result["score"],
            risk_level=result["risk_level"],
            explanation=result["explanation"],
            verified_claims=[],
            findings=findings,
            metrics=[
                finding_count_metric,
                high_severity_metric,
                finding_rate_metric,
            ],
        )