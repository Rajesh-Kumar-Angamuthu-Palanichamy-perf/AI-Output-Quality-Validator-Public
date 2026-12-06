from sentence_transformers import util

from aoqv.similarity.base import SimilarityProvider
from aoqv.similarity.embedding import EmbeddingService


class SemanticSimilarityProvider(SimilarityProvider):

    def __init__(self):

        self.embedding = EmbeddingService()

    def similarity(self, text1: str, text2: str) -> float:

        embedding1 = self.embedding.encode(text1)
        embedding2 = self.embedding.encode(text2)

        score = util.cos_sim(
            embedding1,
            embedding2
        ).item()

        return float(score)

SemanticSimilarity = SemanticSimilarityProvider