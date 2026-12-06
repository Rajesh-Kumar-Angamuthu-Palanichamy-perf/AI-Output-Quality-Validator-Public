from aoqv.hallucination.extractor import ClaimExtractor


def test_empty_response():

    extractor = ClaimExtractor()

    claims = extractor.extract("")

    assert claims == []


def test_single_sentence():

    extractor = ClaimExtractor()

    claims = extractor.extract(
        "Python is open source."
    )

    assert len(claims) == 1


def test_multiple_spaces():

    extractor = ClaimExtractor()

    claims = extractor.extract(
        "Python is popular.    It is easy to learn."
    )

    assert len(claims) == 2


def test_relative_clause_with_factual_assertion():

    extractor = ClaimExtractor()

    response = (
        "Python was created by Guido van Rossum, "
        "who began developing it in 1989."
    )

    claims = extractor.extract(response)

    assert len(claims) == 2

    assert claims[0].text == (
        "Python was created by Guido van Rossum."
    )

    assert claims[1].text == (
        "Guido van Rossum began developing it in 1989."
    )


def test_simple_sentence_remains_single_claim():

    extractor = ClaimExtractor()

    response = (
        "Python was created by Guido van Rossum."
    )

    claims = extractor.extract(response)

    assert len(claims) == 1

    assert claims[0].text == (
        "Python was created by Guido van Rossum."
    )


def test_multiple_sentences_remain_separate_claims():

    extractor = ClaimExtractor()

    response = (
        "Python was created by Guido van Rossum. "
        "It was released in 1991."
    )

    claims = extractor.extract(response)

    assert len(claims) == 2

    assert claims[0].text == (
        "Python was created by Guido van Rossum."
    )

    assert claims[1].text == (
        "It was released in 1991."
    )