from dataclasses import dataclass


@dataclass
class ToxicityFinding:
    category: str
    text: str
    severity: str
    explanation: str