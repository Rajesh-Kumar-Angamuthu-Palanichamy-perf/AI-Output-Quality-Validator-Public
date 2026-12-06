from dataclasses import dataclass


@dataclass
class BiasFinding:

    category: str

    text: str

    severity: str

    explanation: str