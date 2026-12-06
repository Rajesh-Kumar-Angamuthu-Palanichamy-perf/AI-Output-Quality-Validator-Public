from aoqv.evidence.evidence import Evidence
from aoqv.evidence.scorer import EvidenceScorer


def test_weighted_score():

    scorer = EvidenceScorer()

    evidence = Evidence(
        semantic_score=0.80,
        entity_score=1.00,
        keyword_score=0.50,
        exact_match_score=1.00,
    )

    score = scorer.score(evidence)

    assert round(score, 2) == 0.82