import re
from typing import ClassVar


class KeywordExtractor:
    """
    Extracts keywords from text.
    """

    STOP_WORDS: ClassVar[set[str]] = {
        "the",
        "is",
        "was",
        "are",
        "a",
        "an",
        "of",
        "to",
        "in",
        "on",
        "by",
        "for",
        "and",
        "or"
    }

    def extract(self, text: str):

        words = re.findall(r"\b\w+\b", text.lower())

        return [
            word
            for word in words
            if word not in self.STOP_WORDS
        ]
