from aoqv.core.logger import get_logger


def test_logger_exists():

    logger = get_logger("AOQV")

    assert logger.name == "AOQV"