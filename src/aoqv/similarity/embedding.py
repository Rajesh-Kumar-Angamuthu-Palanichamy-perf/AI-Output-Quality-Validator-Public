from aoqv.similarity.model import EmbeddingModel


class EmbeddingService:
    """
    Provides embedding generation for text.
    """

    def __init__(self):
        self.model = EmbeddingModel.get_model()
        self.cache = {}

    def encode(self, text):
        if text not in self.cache:

            self.cache[text] = self.model.encode(
                text,
                convert_to_tensor=True
            )

        return self.cache[text]