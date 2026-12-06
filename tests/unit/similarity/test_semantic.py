from aoqv.similarity.semantic import SemanticSimilarityProvider


def test_semantic_similarity():

    provider = SemanticSimilarityProvider()

    score = provider.similarity(
        "Python was created by Guido van Rossum.",
        "Guido van Rossum created Python."
    )

    assert score > 0.75


def test_semantic_difference():

    provider = SemanticSimilarityProvider()

    score = provider.similarity(
        "Python was created by Guido.",
        "The Eiffel Tower is in Paris."
    )

    assert score < 0.50