from aoqv.evidence.collector import EvidenceCollector

collector = EvidenceCollector()

evidence = collector.collect(
    claim="Python was created by Guido van Rossum.",
    context="Python was created by Guido van Rossum in 1991."
)

print()

print("Semantic :", evidence.semantic_score)
print("Entity   :", evidence.entity_score)
print("Keyword  :", evidence.keyword_score)
print("Exact    :", evidence.exact_match_score)