from aoqv.core.config import ConfigManager
from aoqv.similarity.exact_match import ExactMatchProvider
from aoqv.similarity.semantic import SemanticSimilarityProvider


class SimilarityProviderFactory:
    """
    Creates the configured similarity provider.
    """

    @staticmethod
    def create():
        config = ConfigManager()

        provider = config.get("hallucination.similarity_provider")

        if provider == "semantic":
            return SemanticSimilarityProvider()

        if provider == "exact_match":
            return ExactMatchProvider()

        raise ValueError(
            f"Unknown similarity provider: {provider}"
        )