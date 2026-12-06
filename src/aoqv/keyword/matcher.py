from aoqv.keyword.extractor import KeywordExtractor


class KeywordMatcher:

    def __init__(self):

        self.extractor = KeywordExtractor()

    def score(self, claim: str, context: str):

        claim_words = set(
            self.extractor.extract(claim)
        )

        context_words = set(
            self.extractor.extract(context)
        )

        if not claim_words:
            return 0.0

        overlap = claim_words.intersection(
            context_words
        )

        return len(overlap) / len(claim_words)