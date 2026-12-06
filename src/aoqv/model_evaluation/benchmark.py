from dataclasses import dataclass, field


@dataclass
class BenchmarkComparison:
    """
    Represents the comparison between deterministic AOQV and
    model-assisted evaluation for a single benchmark case.
    """

    case_id: str
    expected_risk: str
    deterministic_risk: str
    model_risk: str
    model_confidence: float
    agreement: bool

    def __post_init__(self):
        valid_levels = {"LOW", "MEDIUM", "HIGH"}

        if not self.case_id:
            raise ValueError("Case ID must not be empty.")

        if self.expected_risk not in valid_levels:
            raise ValueError(
                "Expected risk must be one of: LOW, MEDIUM, HIGH."
            )

        if self.deterministic_risk not in valid_levels:
            raise ValueError(
                "Deterministic risk must be one of: LOW, MEDIUM, HIGH."
            )

        if self.model_risk not in valid_levels:
            raise ValueError(
                "Model risk must be one of: LOW, MEDIUM, HIGH."
            )

        if not isinstance(self.model_confidence, (int, float)):
            raise TypeError("Model confidence must be numeric.")

        if not 0.0 <= self.model_confidence <= 1.0:
            raise ValueError(
                "Model confidence must be between 0.0 and 1.0."
            )

        if not isinstance(self.agreement, bool):
            raise TypeError("Agreement must be a boolean.")


@dataclass
class BenchmarkComparisonReport:
    """
    Aggregate comparison results across benchmark cases.
    """

    total_cases: int
    deterministic_correct: int
    model_correct: int
    evaluator_agreement: int
    comparisons: list[BenchmarkComparison] = field(default_factory=list)

    @property
    def deterministic_accuracy(self) -> float:
        if self.total_cases == 0:
            return 0.0

        return self.deterministic_correct / self.total_cases

    @property
    def model_accuracy(self) -> float:
        if self.total_cases == 0:
            return 0.0

        return self.model_correct / self.total_cases

    @property
    def agreement_rate(self) -> float:
        if self.total_cases == 0:
            return 0.0

        return self.evaluator_agreement / self.total_cases

    @property
    def disagreements(self) -> list[BenchmarkComparison]:
        """
        Return benchmark cases where deterministic and model evaluators
        assigned different risk levels.
        """

        return [
            comparison
            for comparison in self.comparisons
            if not comparison.agreement
        ]


class BenchmarkComparisonCalculator:
    """
    Calculates deterministic-vs-model benchmark performance.
    """

    def compare(self, comparisons) -> BenchmarkComparisonReport:
        total_cases = len(comparisons)

        deterministic_correct = sum(
            1
            for comparison in comparisons
            if comparison.deterministic_risk
            == comparison.expected_risk
        )

        model_correct = sum(
            1
            for comparison in comparisons
            if comparison.model_risk
            == comparison.expected_risk
        )

        evaluator_agreement = sum(
            1
            for comparison in comparisons
            if comparison.agreement
        )

        return BenchmarkComparisonReport(
            total_cases=total_cases,
            deterministic_correct=deterministic_correct,
            model_correct=model_correct,
            evaluator_agreement=evaluator_agreement,
            comparisons=list(comparisons),
        )