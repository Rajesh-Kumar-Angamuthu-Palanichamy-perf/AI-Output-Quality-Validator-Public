from aoqv.core.config import ConfigManager


def test_configuration_loads():
    config = ConfigManager()

    assert config.application_name == "AI Output Quality Validator"