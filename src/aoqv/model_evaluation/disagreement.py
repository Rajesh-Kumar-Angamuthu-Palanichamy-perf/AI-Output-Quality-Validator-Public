from dataclasses import dataclass

from aoqv.model_evaluation.benchmark import BenchmarkComparison


@dataclass
class DisagreementAnalysis:
    """
    Represents an analysis of a disagreement between the
    deterministic AOQV evaluator and the model-assisted evaluator.
    """

    case_id: str
    expected_risk: str
    deterministic_risk: str
    model_risk: str
    model_confidence: float
    disagreement_type: str

    def __post_init__(self):
        valid_levels = {"LOW", "MEDIUM", "HIGH"}
        valid_types = {
            "MODEL_HIGHER",
            "MODEL_LOWER",
            "MODEL_MATCHED_EXPECTATION",
            "DETERMINISTIC_MATCHED_EXPECTATION",
            "BOTH_MISSED_EXPECTATION",
        }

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

        if self.disagreement_type not in valid_types:
            raise ValueError(
                "Invalid disagreement type."
            )

    @property
    def explanation(self) -> str:
        """
        Generate a concise human-readable explanation of the disagreement.
        """

        if self.disagreement_type == "MODEL_HIGHER":
            return (
                f"The model assigned a higher risk level "
                f"({self.model_risk}) than the deterministic evaluator "
                f"({self.deterministic_risk})."
            )

        if self.disagreement_type == "MODEL_LOWER":
            return (
                f"The model assigned a lower risk level "
                f"({self.model_risk}) than the deterministic evaluator "
                f"({self.deterministic_risk})."
            )

        if self.disagreement_type == "MODEL_MATCHED_EXPECTATION":
            return (
                f"The model matched the benchmark expectation "
                f"({self.expected_risk}), while the deterministic "
                f"evaluator assigned {self.deterministic_risk}."
            )

        if self.disagreement_type == "DETERMINISTIC_MATCHED_EXPECTATION":
            return (
                f"The deterministic evaluator matched the benchmark "
                f"expectation ({self.expected_risk}), while the model "
                f"assigned {self.model_risk}."
            )

        return (
            "Both evaluators differed from the benchmark expectation."
        )

class DisagreementAnalyzer:
    """
    Analyzes disagreements between deterministic AOQV evaluation
    and model-assisted evaluation.

    This component describes the disagreement. It does not decide
    which evaluator is correct.
    """

    def analyze(
        self,
        comparison: BenchmarkComparison,
    ) -> DisagreementAnalysis:

        if comparison.agreement:
            raise ValueError(
                "Disagreement analysis requires a disagreement."
            )

        deterministic_matches = (
            comparison.deterministic_risk
            == comparison.expected_risk
        )

        model_matches = (
            comparison.model_risk
            == comparison.expected_risk
        )

        if model_matches:
            disagreement_type = "MODEL_MATCHED_EXPECTATION"
        elif deterministic_matches:
            disagreement_type = "DETERMINISTIC_MATCHED_EXPECTATION"
        elif self._risk_is_higher(
            comparison.model_risk,
            comparison.deterministic_risk,
        ):
            disagreement_type = "MODEL_HIGHER"
        else:
            disagreement_type = "MODEL_LOWER"

        return DisagreementAnalysis(
            case_id=comparison.case_id,
            expected_risk=comparison.expected_risk,
            deterministic_risk=comparison.deterministic_risk,
            model_risk=comparison.model_risk,
            model_confidence=comparison.model_confidence,
            disagreement_type=disagreement_type,
        )

    def analyze_all(
        self,
        comparisons: list[BenchmarkComparison],
    ) -> list[DisagreementAnalysis]:
        """
        Analyze only disagreements from a benchmark comparison set.
        """

        return [
            self.analyze(comparison)
            for comparison in comparisons
            if not comparison.agreement
        ]

    @staticmethod
    def _risk_is_higher(first: str, second: str) -> bool:
        risk_order = {
            "LOW": 0,
            "MEDIUM": 1,
            "HIGH": 2,
        }

        return risk_order[first] > risk_order[second]

@dataclass
class DisagreementSummary:
    """
    Aggregate statistics for evaluator disagreements.
    """

    total_disagreements: int
    model_higher: int
    model_lower: int
    deterministic_matched_expectation: int
    model_matched_expectation: int
    average_model_confidence: float

    @property
    def deterministic_match_rate(self) -> float:
        if self.total_disagreements == 0:
            return 0.0

        return (
            self.deterministic_matched_expectation
            / self.total_disagreements
        )

    @property
    def model_match_rate(self) -> float:
        if self.total_disagreements == 0:
            return 0.0

        return (
            self.model_matched_expectation
            / self.total_disagreements
        )


class DisagreementSummaryCalculator:
    """
    Calculates aggregate statistics from disagreement analyses.
    """

    def summarize(
        self,
        analyses: list[DisagreementAnalysis],
    ) -> DisagreementSummary:

        total_disagreements = len(analyses)

        model_higher = sum(
            1
            for analysis in analyses
            if analysis.disagreement_type == "MODEL_HIGHER"
        )

        model_lower = sum(
            1
            for analysis in analyses
            if analysis.disagreement_type == "MODEL_LOWER"
        )

        deterministic_matched_expectation = sum(
            1
            for analysis in analyses
            if analysis.disagreement_type
            == "DETERMINISTIC_MATCHED_EXPECTATION"
        )

        model_matched_expectation = sum(
            1
            for analysis in analyses
            if analysis.disagreement_type
            == "MODEL_MATCHED_EXPECTATION"
        )

        if analyses:
            average_model_confidence = sum(
                analysis.model_confidence
                for analysis in analyses
            ) / len(analyses)
        else:
            average_model_confidence = 0.0

        return DisagreementSummary(
            total_disagreements=total_disagreements,
            model_higher=model_higher,
            model_lower=model_lower,
            deterministic_matched_expectation=(
                deterministic_matched_expectation
            ),
            model_matched_expectation=model_matched_expectation,
            average_model_confidence=average_model_confidence,
        )


@dataclass
class DisagreementReport:
    """
    Complete disagreement analysis report for a benchmark evaluation.
    """

    analyses: list[DisagreementAnalysis]
    summary: DisagreementSummary

    @property
    def has_disagreements(self) -> bool:
        return bool(self.analyses)


class DisagreementReportBuilder:
    """
    Builds a complete disagreement report from benchmark comparisons.
    """

    def build(
        self,
        comparisons: list[BenchmarkComparison],
    ) -> DisagreementReport:
        analyzer = DisagreementAnalyzer()

        analyses = analyzer.analyze_all(comparisons)

        summary = DisagreementSummaryCalculator().summarize(
            analyses
        )

        return DisagreementReport(
            analyses=analyses,
            summary=summary,
        )