from dataclasses import dataclass


@dataclass
class VerifiedClaim:
    """
    Represents the evaluation result
    of a single extracted claim.
    """

    text: str

    similarity: float

    supported: bool

    evidence: str