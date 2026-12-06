from aoqv.similarity.exact_match import ExactMatchProvider


def test_exact_match():

    provider = ExactMatchProvider()

    score = provider.similarity(
        "Python was created by Guido",
        "Python was created by Guido"
    )

    assert score == 1.0

def test_no_match():

    provider = ExactMatchProvider()

    score = provider.similarity(
        "Python is owned by Microsoft",
        "Python was created by Guido."
    )

    assert score == 0.0