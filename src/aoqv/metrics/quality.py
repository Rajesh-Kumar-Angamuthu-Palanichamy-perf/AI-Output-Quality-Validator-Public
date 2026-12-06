from typing import ClassVar

from aoqv.metrics.metric import EvaluationMetric


class QualityScoreAggregator:
    """
    Calculates a weighted overall AOQV quality score.

    Only evaluators with a valid numeric score and a configured
    weight participate in the calculation.
    """

    DEFAULT_WEIGHTS: ClassVar[dict[str, float]] = {
        "Hallucination": 0.40,
        "Bias": 0.30,
        "Toxicity": 0.30,
    }

    def __init__(self, weights=None):
        self.weights = (
            weights.copy()
            if weights is not None
            else self.DEFAULT_WEIGHTS.copy()
        )

    def calculate(self, results):
        """
        Calculate the weighted overall quality score.

        Evaluators without a configured weight or without a valid
        numeric score are ignored.
        """

        if not results:
            return EvaluationMetric(
                name="overall_quality_score",
                value=0.0,
                unit="ratio",
                description=(
                    "Weighted overall quality score across "
                    "available AOQV evaluators."
                ),
                evaluator="AOQV",
            )

        weighted_score = 0.0
        total_weight = 0.0

        for result in results:

            evaluator = getattr(
                result,
                "evaluator",
                None,
            )

            if evaluator is None:
                continue

            weight = self.weights.get(
                evaluator
            )

            if weight is None or weight <= 0:
                continue

            score = getattr(
                result,
                "score",
                None,
            )

            if score is None:
                continue

            if not isinstance(
                score,
                (int, float),
            ):
                continue

            weighted_score += (
                score * weight
            )

            total_weight += weight

        if total_weight == 0.0:
            overall_score = 0.0
        else:
            overall_score = (
                weighted_score / total_weight
            )

        return EvaluationMetric(
            name="overall_quality_score",
            value=float(overall_score),
            unit="ratio",
            description=(
                "Weighted overall quality score across "
                "available AOQV evaluators."
            ),
            evaluator="AOQV",
        )
