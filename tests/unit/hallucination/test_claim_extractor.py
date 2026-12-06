from aoqv.hallucination.extractor import ClaimExtractor


def test_extracts_coordinated_factual_claims():
    extractor = ClaimExtractor()

    claims = extractor.extract(
        "It was first released in 1991 and is widely used for web development."
    )

    texts = [claim.text for claim in claims]

    assert len(texts) == 2
    assert any("released" in text and "1991" in text for text in texts)
    assert any("used" in text and "web development" in text for text in texts)


def test_extracts_creation_claim_and_date_claim_separately():
    extractor = ClaimExtractor()

    claims = extractor.extract(
        "Python was created by Guido van Rossum in 1991."
    )

    texts = [claim.text for claim in claims]

    assert len(texts) == 2
    assert "Python was created by Guido van Rossum." in texts
    assert "Python created in 1991." in texts


def test_existing_simple_claim_remains_single_claim():
    extractor = ClaimExtractor()

    claims = extractor.extract(
        "Python is a programming language."
    )

    assert len(claims) == 1
    assert claims[0].text == "Python is a programming language."