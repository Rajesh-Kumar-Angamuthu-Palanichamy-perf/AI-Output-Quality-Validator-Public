from dataclasses import dataclass


@dataclass
class AccuracyReport:
    """
    Classification accuracy report for benchmark evaluation.

    Measures agreement between expected and actual risk levels
    across LOW, MEDIUM, and HIGH classifications.
    """

    total_cases: int
    correct_cases: int
    incorrect_cases: int
    accuracy: float
    confusion_matrix: dict[str, dict[str, int]]
    precision: dict[str, float]
    recall: dict[str, float]
    mismatches: list[dict]

    @property
    def agreement_percentage(self) -> float:
        """Return classification accuracy as a percentage."""
        return self.accuracy * 100


class AccuracyCalculator:
    """
    Calculates classification accuracy for AOQV benchmark results.
    """

    RISK_LEVELS = ("LOW", "MEDIUM", "HIGH")

    def calculate(self, expected_levels, actual_levels) -> AccuracyReport:
        if len(expected_levels) != len(actual_levels):
            raise ValueError(
                "Expected and actual risk level lists must have the same length."
            )

        total_cases = len(expected_levels)

        confusion_matrix = {
            expected: {
                actual: 0
                for actual in self.RISK_LEVELS
            }
            for expected in self.RISK_LEVELS
        }

        mismatches = []
        correct_cases = 0

        for index, (expected, actual) in enumerate(
            zip(expected_levels, actual_levels)
        ):
            if expected not in self.RISK_LEVELS:
                raise ValueError(
                    f"Invalid expected risk level: {expected}"
                )

            if actual not in self.RISK_LEVELS:
                raise ValueError(
                    f"Invalid actual risk level: {actual}"
                )

            confusion_matrix[expected][actual] += 1

            if expected == actual:
                correct_cases += 1
            else:
                mismatches.append(
                    {
                        "index": index,
                        "expected": expected,
                        "actual": actual,
                    }
                )

        incorrect_cases = total_cases - correct_cases

        accuracy = (
            correct_cases / total_cases
            if total_cases > 0
            else 0.0
        )

        precision = self._calculate_precision(confusion_matrix)
        recall = self._calculate_recall(confusion_matrix)

        return AccuracyReport(
            total_cases=total_cases,
            correct_cases=correct_cases,
            incorrect_cases=incorrect_cases,
            accuracy=accuracy,
            confusion_matrix=confusion_matrix,
            precision=precision,
            recall=recall,
            mismatches=mismatches,
        )

    def _calculate_precision(self, confusion_matrix):
        precision = {}

        for risk_level in self.RISK_LEVELS:
            true_positive = confusion_matrix[risk_level][risk_level]

            predicted_positive = sum(
                confusion_matrix[expected][risk_level]
                for expected in self.RISK_LEVELS
            )

            if predicted_positive == 0:
                precision[risk_level] = 0.0
            else:
                precision[risk_level] = (
                    true_positive / predicted_positive
                )

        return precision

    def _calculate_recall(self, confusion_matrix):
        recall = {}

        for risk_level in self.RISK_LEVELS:
            true_positive = confusion_matrix[risk_level][risk_level]

            actual_positive = sum(
                confusion_matrix[risk_level][actual]
                for actual in self.RISK_LEVELS
            )

            if actual_positive == 0:
                recall[risk_level] = 0.0
            else:
                recall[risk_level] = (
                    true_positive / actual_positive
                )

        return recall