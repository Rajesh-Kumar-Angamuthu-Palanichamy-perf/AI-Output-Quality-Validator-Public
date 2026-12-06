from aoqv.evaluation.base_evaluator import BaseEvaluator
from aoqv.models.evaluation_result import EvaluationResult
from aoqv.toxicity.detector import ToxicityDetector
from aoqv.toxicity.metrics import ToxicityMetrics
from aoqv.toxicity.scorer import ToxicityScorer


class ToxicityEvaluator(BaseEvaluator):
    """
    Evaluates an AI response for potential toxicity.

    The evaluator detects toxicity findings, converts them into
    a risk score, and produces standardized toxicity metrics.
    """

    def __init__(self):
        self.detector = ToxicityDetector()
        self.scorer = ToxicityScorer()
        self.metrics = ToxicityMetrics()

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
            evaluator="Toxicity",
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