from aoqv.evidence.collector import EvidenceCollector


def test_collect_supported_claim():

    collector = EvidenceCollector()

    evidence = collector.collect(
        "Python was created by Guido van Rossum.",
        "Python was created by Guido van Rossum in 1991."
    )

    assert evidence.semantic_score >= 0.0
    assert evidence.semantic_score <= 1.0

    assert evidence.entity_score >= 0.0
    assert evidence.entity_score <= 1.0

    assert evidence.keyword_score >= 0.0
    assert evidence.keyword_score <= 1.0

    assert evidence.exact_match_score == 0.0