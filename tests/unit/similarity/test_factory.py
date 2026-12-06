from aoqv.similarity.factory import SimilarityProviderFactory
from aoqv.similarity.semantic import SemanticSimilarity


def test_factory_returns_provider():

    provider = SimilarityProviderFactory.create()

    assert isinstance(provider, SemanticSimilarity)