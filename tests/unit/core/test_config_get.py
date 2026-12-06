from aoqv.core.config import ConfigManager


def test_get_hallucination_threshold():

    config = ConfigManager()

    assert (
        config.get(
            "hallucination.thresholds.low"
        )
        == 0.80
    )


def test_get_similarity_provider():

    config = ConfigManager()
    provider = config.get("hallucination.similarity_provider")

    assert provider in [
        "exact_match",
        "semantic"
    ]