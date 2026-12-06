from dataclasses import dataclass, field


@dataclass
class Evidence:

    semantic_score: float
    entity_score: float
    keyword_score: float
    exact_match_score: float
    contradictions: list = field(default_factory=list)