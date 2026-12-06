from abc import ABC, abstractmethod


class SimilarityProvider(ABC):
    """
    Base interface for all similarity providers.
    """

    @abstractmethod
    def similarity(self, text1: str, text2: str) -> float:
        """
        Returns a similarity score   between 0.0 and 1.0.
        """
