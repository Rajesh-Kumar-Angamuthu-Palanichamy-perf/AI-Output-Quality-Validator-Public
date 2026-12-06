from aoqv.hallucination.claim import Claim
from aoqv.hallucination.verifier import ClaimVerifier


def test_claim_verification():

    verifier = ClaimVerifier()

    claims = [
        Claim("Python was created by Guido van Rossum"),
        Claim("Python is owned by Microsoft")
    ]

    verified = verifier.verify(
        claims,
        "Python was created by Guido van Rossum."
    )

    assert verified[0].supported
    assert not verified[1].supported