from dataclasses import dataclass


@dataclass
class EvaluatorReliability:
    """
    Represents reliability measurements for an evaluator.
    """

    evaluator: str
    total_cases: int
    correct_cases: int
    agreement_rate: float

    def __post_init__(self):
        if not self.evaluator:
            raise ValueError("Evaluator name must not be empty.")

        if self.total_cases < 0:
            raise ValueError("Total cases cannot be negative.")

        if self.correct_cases < 0:
            raise ValueError("Correct cases cannot be negative.")

        if self.correct_cases > self.total_cases:
            raise ValueError(
                "Correct cases cannot exceed total cases."
            )

        if not 0.0 <= self.agreement_rate <= 1.0:
            raise ValueError(
                "Agreement rate must be between 0.0 and 1.0."
            )

    @property
    def accuracy_percentage(self) -> float:
        return self.agreement_rate * 100.0


@dataclass
class CrossEvaluatorReliability:
    """
    Represents reliability measurements across multiple evaluators.
    """

    evaluator_results: list[EvaluatorReliability]

    @property
    def evaluator_count(self) -> int:
        return len(self.evaluator_results)

    @property
    def average_agreement_rate(self) -> float:
        if not self.evaluator_results:
            return 0.0

        return sum(
            result.agreement_rate
            for result in self.evaluator_results
        ) / len(self.evaluator_results)

class ReliabilityCalculator:
    """
    Calculates evaluator reliability from benchmark comparisons.
    """

    def calculate(
        self,
        evaluator: str,
        total_cases: int,
        correct_cases: int,
    ) -> EvaluatorReliability:
        if total_cases < 0:
            raise ValueError("Total cases cannot be negative.")

        if correct_cases < 0:
            raise ValueError("Correct cases cannot be negative.")

        if correct_cases > total_cases:
            raise ValueError(
                "Correct cases cannot exceed total cases."
            )

        agreement_rate = (
            correct_cases / total_cases
            if total_cases
            else 0.0
        )

        return EvaluatorReliability(
            evaluator=evaluator,
            total_cases=total_cases,
            correct_cases=correct_cases,
            agreement_rate=agreement_rate,
        )