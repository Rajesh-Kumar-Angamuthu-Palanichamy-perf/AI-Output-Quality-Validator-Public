from aoqv.evidence.evidence import Evidence
from aoqv.evidence.scorer import EvidenceScorer

evidence = Evidence(
    semantic_score=0.90,
    entity_score=1.00,
    keyword_score=0.80,
    exact_match_score=0.50
)

scorer = EvidenceScorer()

score = scorer.score(evidence)

print(score)