from abc import ABC, abstractmethod


class LLMProvider(ABC):
    """
    Provider-neutral interface for language model inference.

    Concrete providers are responsible only for communicating with
    the selected language model and returning its raw textual output.
    """

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """
        Generate a model response for the supplied prompt.

        Args:
            prompt: Prompt sent to the language model.

        Returns:
            Raw textual response from the model.
        """
        raise NotImplementedError