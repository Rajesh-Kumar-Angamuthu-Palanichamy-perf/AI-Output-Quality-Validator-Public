from aoqv.decision.engine import DecisionEngine
from aoqv.evaluation.base_evaluator import BaseEvaluator
from aoqv.evidence.collector import EvidenceCollector
from aoqv.evidence.scorer import EvidenceScorer
from aoqv.hallucination.extractor import ClaimExtractor
from aoqv.hallucination.metrics import HallucinationMetrics
from aoqv.hallucination.policy import HallucinationPolicy
from aoqv.hallucination.verifier import ClaimVerifier
from aoqv.models.evaluation_result import EvaluationResult


class HallucinationEvaluator(BaseEvaluator):
    """
    Evaluates an AI response for potential hallucinations.

    The evaluator extracts claims, verifies them against the
    supplied reference context, determines a risk level, and
    produces standardized hallucination metrics.
    """

    def __init__(self):
        self.extractor = ClaimExtractor()
        self.verifier = ClaimVerifier()

        self.evidence_collector = EvidenceCollector()
        self.evidence_scorer = EvidenceScorer()
        self.decision_engine = DecisionEngine()

        self.metrics = HallucinationMetrics()

    def evaluate(self, request):
        claims = self.extractor.extract(request.response)

        verified = self.verifier.verify(
            claims,
            request.context,
        )

        supported = sum(
            claim.supported
            for claim in verified
        )

        if not verified:
            score = 0.0
        else:
            score = supported / len(verified)

        policy = HallucinationPolicy()

        if score >= policy.low:
            risk = "LOW"
        elif score >= policy.medium:
            risk = "MEDIUM"
        else:
            risk = "HIGH"

        support_rate_metric = (
            self.metrics.calculate_support_rate(verified)
        )

        return EvaluationResult(
            evaluator="Hallucination",
            score=score,
            risk_level=risk,
            explanation=f"{supported}/{len(verified)} claims supported",
            verified_claims=verified,
            metrics=[
                support_rate_metric,
            ],
        )