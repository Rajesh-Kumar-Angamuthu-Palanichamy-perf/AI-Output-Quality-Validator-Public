from dataclasses import dataclass


@dataclass
class BenchmarkThresholdPolicy:
    """
    Defines acceptable benchmark regression thresholds.
    """

    minimum_overall_accuracy: float = 0.95
    maximum_error_rate: float = 0.05
    maximum_false_positives: int = 0
    maximum_false_negatives: int = 0

    def validate(self) -> None:
        if not 0.0 <= self.minimum_overall_accuracy <= 1.0:
            raise ValueError("minimum_overall_accuracy must be between 0.0 and 1.0")

        if not 0.0 <= self.maximum_error_rate <= 1.0:
            raise ValueError("maximum_error_rate must be between 0.0 and 1.0")

        if self.maximum_false_positives < 0:
            raise ValueError("maximum_false_positives must be non-negative")

        if self.maximum_false_negatives < 0:
            raise ValueError("maximum_false_negatives must be non-negative")