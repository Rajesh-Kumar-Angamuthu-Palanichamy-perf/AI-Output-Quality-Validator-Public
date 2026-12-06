from pathlib import Path

import yaml

from aoqv.metrics.benchmark_threshold import BenchmarkThresholdPolicy


class BenchmarkThresholdLoader:
    """Load benchmark threshold policies from YAML configuration."""

    def load(self, path=None):
        if path is None:
            path = (
                Path(__file__).resolve().parents[1]
                / "config"
                / "benchmark_threshold.yaml"
            )

        with open(path, encoding="utf-8") as file:
            data = yaml.safe_load(file) or {}

        policy = BenchmarkThresholdPolicy(**data)
        policy.validate()

        return policy
