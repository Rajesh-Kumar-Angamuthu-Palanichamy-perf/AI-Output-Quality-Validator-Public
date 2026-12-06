import json
from pathlib import Path

from aoqv.metrics.benchmark_history import BenchmarkHistoryEntry


class BenchmarkHistoryStore:
    """Persist benchmark history as a version-controlled JSON file."""

    def __init__(self, path="datasets/benchmark/history.json"):
        self.path = Path(path)

    def load(self) -> list[BenchmarkHistoryEntry]:
        if not self.path.exists():
            return []

        data = json.loads(self.path.read_text(encoding="utf-8"))
        return [BenchmarkHistoryEntry(**entry) for entry in data]

    def append(self, entry: BenchmarkHistoryEntry) -> None:
        history = self.load()

        if any(existing.version == entry.version for existing in history):
            raise ValueError(
                f"Benchmark history already contains version: {entry.version}"
            )

        history.append(entry)

        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(
                [item.to_dict() for item in history],
                indent=2,
            ) + "\n",
            encoding="utf-8",
        )
