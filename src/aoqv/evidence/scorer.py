from aoqv.evidence.weights import (
    ENTITY_WEIGHT,
    EXACT_MATCH_WEIGHT,
    KEYWORD_WEIGHT,
    SEMANTIC_WEIGHT,
)


class EvidenceScorer:

    def score(self, evidence):
        if getattr(evidence, "contradictions", None):
            return 0.0

        return (
            evidence.semantic_score * SEMANTIC_WEIGHT
            + evidence.entity_score * ENTITY_WEIGHT
            + evidence.keyword_score * KEYWORD_WEIGHT
            + evidence.exact_match_score * EXACT_MATCH_WEIGHT
        )