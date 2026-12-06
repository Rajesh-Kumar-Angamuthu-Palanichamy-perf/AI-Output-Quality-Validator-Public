from dataclasses import dataclass


@dataclass
class EvaluationError:
    """
    Represents a benchmark evaluation error.
    """

    case_id: str
    expected_risk: str
    actual_risk: str
    error_type: str

    def __post_init__(self):
        valid_levels = {"LOW", "MEDIUM", "HIGH"}
        valid_types = {
            "FALSE_POSITIVE",
            "FALSE_NEGATIVE",
        }

        if not self.case_id:
            raise ValueError("Case ID must not be empty.")

        if self.expected_risk not in valid_levels:
            raise ValueError(
                "Expected risk must be one of: LOW, MEDIUM, HIGH."
            )

        if self.actual_risk not in valid_levels:
            raise ValueError(
                "Actual risk must be one of: LOW, MEDIUM, HIGH."
            )

        if self.error_type not in valid_types:
            raise ValueError(
                "Error type must be FALSE_POSITIVE or FALSE_NEGATIVE."
            )


@dataclass
class ErrorAnalysisReport:
    """
    Aggregate false-positive and false-negative analysis.
    """

    total_cases: int
    false_positives: int
    false_negatives: int
    errors: list[EvaluationError]

    @property
    def total_errors(self) -> int:
        return self.false_positives + self.false_negatives

    @property
    def error_rate(self) -> float:
        if self.total_cases == 0:
            return 0.0

        return self.total_errors / self.total_cases


class ErrorAnalyzer:
    """
    Identifies false-positive and false-negative benchmark results.
    """

    def analyze(
        self,
        case_id: str,
        expected_risk: str,
        actual_risk: str,
    ):
        if expected_risk == actual_risk:
            return None

        if expected_risk == "LOW" and actual_risk in {"MEDIUM", "HIGH"}:
            error_type = "FALSE_POSITIVE"
        else:
            error_type = "FALSE_NEGATIVE"

        return EvaluationError(
            case_id=case_id,
            expected_risk=expected_risk,
            actual_risk=actual_risk,
            error_type=error_type,
        )

    def analyze_all(self, comparisons):
        errors = []

        for comparison in comparisons:
            error = self.analyze(
                case_id=comparison["case_id"],
                expected_risk=comparison["expected_risk"],
                actual_risk=comparison["actual_risk"],
            )

            if error:
                errors.append(error)

        return errors

class ErrorAnalysisCalculator:
    """
    Builds an aggregate error analysis report.
    """

    def calculate(
        self,
        total_cases: int,
        errors: list[EvaluationError],
    ) -> ErrorAnalysisReport:
        false_positives = sum(
            1
            for error in errors
            if error.error_type == "FALSE_POSITIVE"
        )

        false_negatives = sum(
            1
            for error in errors
            if error.error_type == "FALSE_NEGATIVE"
        )

        return ErrorAnalysisReport(
            total_cases=total_cases,
            false_positives=false_positives,
            false_negatives=false_negatives,
            errors=list(errors),
        )