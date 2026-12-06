from dataclasses import dataclass


@dataclass
class EvaluationMetric:
    """
    Standardized AOQV evaluation metric.

    A metric represents a measurable quality characteristic
    produced by an AOQV evaluator.
    """

    name: str
    value: float
    unit: str
    description: str
    evaluator: str

    def __post_init__(self):
        if not self.name:
            raise ValueError(
                "Metric name must not be empty."
            )

        if not self.unit:
            raise ValueError(
                "Metric unit must not be empty."
            )

        if not self.evaluator:
            raise ValueError(
                "Metric evaluator must not be empty."
            )

        if not isinstance(
            self.value,
            (int, float),
        ):
            raise TypeError(
                "Metric value must be numeric."
            )

        if not self.description:
            raise ValueError(
                "Metric description must not be empty."
            )