from aoqv.evidence.weights import (
    ENTITY_WEIGHT,
    EXACT_MATCH_WEIGHT,
    KEYWORD_WEIGHT,
    SEMANTIC_WEIGHT,
)

print("Semantic :", SEMANTIC_WEIGHT)
print("Entity   :", ENTITY_WEIGHT)
print("Keyword  :", KEYWORD_WEIGHT)
print("Exact    :", EXACT_MATCH_WEIGHT)

print()

print(
    SEMANTIC_WEIGHT
    + ENTITY_WEIGHT
    + KEYWORD_WEIGHT
    + EXACT_MATCH_WEIGHT
)