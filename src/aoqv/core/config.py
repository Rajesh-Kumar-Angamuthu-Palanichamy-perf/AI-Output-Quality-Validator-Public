"""
Configuration manager for AOQV.

Loads application settings from packaged YAML configuration files
by default, while allowing an explicit configuration directory.
"""

from pathlib import Path

import yaml


class ConfigManager:
    """Loads configuration files for the application."""

    def __init__(self, config_directory=None):
        if config_directory is None:
            self._config_dir = Path(__file__).resolve().parents[1] / "config"
        else:
            self._config_dir = Path(config_directory)

        self.config = self._load_yaml("config.yaml")
        self.models = self._load_yaml("models.yaml")
        self.thresholds = self._load_yaml("thresholds.yaml")
        self.hallucination = self._load_yaml("hallucination.yaml")

    def _load_yaml(self, filename: str) -> dict:
        path = self._config_dir / filename

        if not path.exists():
            raise FileNotFoundError(f"Configuration file not found: {path}")

        with open(path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file) or {}

    @property
    def application_name(self):
        return self.config["application"]["name"]

    @property
    def version(self):
        return self.config["application"]["version"]

    @property
    def default_model(self):
        return self.models["default_model"]

    def get(self, path: str, default=None):
        sections = {
            "config": self.config,
            "models": self.models,
            "thresholds": self.thresholds,
            "hallucination": self.hallucination,
        }

        keys = path.split(".")
        data = sections.get(keys[0])

        if data is None:
            return default

        for key in keys[1:]:
            if not isinstance(data, dict):
                return default

            data = data.get(key)

            if data is None:
                return default

        return data
