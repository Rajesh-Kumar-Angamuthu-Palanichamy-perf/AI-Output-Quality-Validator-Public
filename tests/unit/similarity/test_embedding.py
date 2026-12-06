from aoqv.similarity.embedding import EmbeddingService


def test_embedding_cache():

    service = EmbeddingService()

    emb1 = service.encode("Python")

    emb2 = service.encode("Python")

    assert emb1 is emb2