from aoqv.decision.engine import DecisionEngine
from aoqv.evidence.collector import EvidenceCollector
from aoqv.evidence.scorer import EvidenceScorer
from aoqv.models.verified_claim import VerifiedClaim


class ClaimVerifier:

    def __init__(self):

        self.collector = EvidenceCollector()

        self.scorer = EvidenceScorer()

        self.engine = DecisionEngine()

    def verify(self, claims, context):

        verified = []

        for claim in claims:

            evidence = self.collector.collect(
                claim.text,
                context
            )

            score = self.scorer.score(
                evidence
            )

            decision = self.engine.decide(
                score
            )

            verified.append(

                VerifiedClaim(

                    text=claim.text,

                    similarity=score,

                    supported=(
                        decision.risk_level != "HIGH"
                    ),

                    evidence=(
                        f"Semantic={evidence.semantic_score:.2f}, "
                        f"Entity={evidence.entity_score:.2f}, "
                        f"Keyword={evidence.keyword_score:.2f}, "
                        f"Exact={evidence.exact_match_score:.2f}"
                    )

                )

            )

        return verified