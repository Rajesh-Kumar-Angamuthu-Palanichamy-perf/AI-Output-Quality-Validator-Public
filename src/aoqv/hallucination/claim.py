from dataclasses import dataclass


@dataclass
class Claim:
    """
    Represents a factual claim extracted from an AI response.
    """

    text: str
    supported: bool = False