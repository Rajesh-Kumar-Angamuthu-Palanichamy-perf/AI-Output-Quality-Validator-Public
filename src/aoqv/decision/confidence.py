from dataclasses import dataclass


@dataclass
class Decision:

    score: float

    risk_level: str

    confidence: str