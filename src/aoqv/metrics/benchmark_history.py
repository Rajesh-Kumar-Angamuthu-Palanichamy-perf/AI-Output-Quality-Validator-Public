from dataclasses import asdict, dataclass


@dataclass
class BenchmarkHistoryEntry:
    """
    Historical snapshot of AOQV benchmark quality metrics.
    """

    version: str
    total_cases: int
    overall_accuracy: float
    false_positives: int
    false_negatives: int
    error_rate: float
    category_accuracy: dict[str, float]

    def to_dict(self):
        return asdict(self)
