from aoqv.core.config import ConfigManager


class HallucinationPolicy:

    def __init__(self):

        config = ConfigManager()

        self.low = config.get(
            "hallucination.thresholds.low"
        )

        self.medium = config.get(
            "hallucination.thresholds.medium"
        )

        self.high = config.get(
            "hallucination.thresholds.high"
        )

        self.similarity_provider = config.get(
            "hallucination.similarity_provider"
        )

        self.minimum_supported_claims = config.get(
            "hallucination.minimum_supported_claims"
        )