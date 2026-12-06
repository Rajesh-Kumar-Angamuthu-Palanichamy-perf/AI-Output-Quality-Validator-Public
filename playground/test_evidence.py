from aoqv.evidence.evidence import Evidence

evidence = Evidence(
    semantic_score=0.95,
    entity_score=1.0,
    keyword_score=0.80,
    exact_match_score=0.0
)

print(evidence)