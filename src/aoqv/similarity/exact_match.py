from aoqv.similarity.base import SimilarityProvider


class ExactMatchProvider(SimilarityProvider):

    def similarity(self, text1: str, text2: str) -> float:
        if text1.strip().lower() == text2.strip().lower():
            return 1.0

        return 0.0


# Backward-compatible alias
ExactMatchSimilarity = ExactMatchProvider