from dataclasses import dataclass
from itertools import pairwise

from aoqv.metrics.benchmark_history import BenchmarkHistoryEntry


@dataclass
class BenchmarkTrend:
    previous_version: str
    current_version: str
    accuracy_change: float
    error_rate_change: float


class BenchmarkTrendCalculator:
    """Calculate benchmark quality changes between history snapshots."""

    def calculate(
        self,
        history: list[BenchmarkHistoryEntry],
    ) -> list[BenchmarkTrend]:
        if len(history) < 2:
            return []

        trends = []

        for previous, current in pairwise(history):
            trends.append(
                BenchmarkTrend(
                    previous_version=previous.version,
                    current_version=current.version,
                    accuracy_change=(
                        current.overall_accuracy
                        - previous.overall_accuracy
                    ),
                    error_rate_change=(
                        current.error_rate
                        - previous.error_rate
                    ),
                )
            )

        return trends

