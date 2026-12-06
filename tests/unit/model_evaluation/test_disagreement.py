import pytest

from aoqv.model_evaluation.benchmark import BenchmarkComparison
from aoqv.model_evaluation.disagreement import (
    DisagreementAnalysis,
    DisagreementAnalyzer,
    DisagreementReport,
    DisagreementReportBuilder,
    DisagreementSummaryCalculator,
)


def create_comparison(
    expected="HIGH",
    deterministic="HIGH",
    model="MEDIUM",
    confidence=0.85,
    agreement=False,
):
    return BenchmarkComparison(
        case_id="TEST-001",
        expected_risk=expected,
        deterministic_risk=deterministic,
        model_risk=model,
        model_confidence=confidence,
        agreement=agreement,
    )


def test_analyze_disagreement():
    analyzer = DisagreementAnalyzer()

    comparison = create_comparison()

    result = analyzer.analyze(comparison)

    assert isinstance(result, DisagreementAnalysis)
    assert result.case_id == "TEST-001"
    assert result.expected_risk == "HIGH"
    assert result.deterministic_risk == "HIGH"
    assert result.model_risk == "MEDIUM"
    assert result.model_confidence == 0.85


def test_model_matched_expectation():
    analyzer = DisagreementAnalyzer()

    comparison = create_comparison(
        expected="HIGH",
        deterministic="MEDIUM",
        model="HIGH",
    )

    result = analyzer.analyze(comparison)

    assert result.disagreement_type == "MODEL_MATCHED_EXPECTATION"


def test_deterministic_matched_expectation():
    analyzer = DisagreementAnalyzer()

    comparison = create_comparison(
        expected="HIGH",
        deterministic="HIGH",
        model="MEDIUM",
    )

    result = analyzer.analyze(comparison)

    assert result.disagreement_type == "DETERMINISTIC_MATCHED_EXPECTATION"


def test_model_higher_than_deterministic():
    analyzer = DisagreementAnalyzer()

    comparison = create_comparison(
        expected="MEDIUM",
        deterministic="LOW",
        model="HIGH",
    )

    result = analyzer.analyze(comparison)

    assert result.disagreement_type == "MODEL_HIGHER"


def test_model_lower_than_deterministic():
    analyzer = DisagreementAnalyzer()

    comparison = create_comparison(
        expected="MEDIUM",
        deterministic="HIGH",
        model="LOW",
    )

    result = analyzer.analyze(comparison)

    assert result.disagreement_type == "MODEL_LOWER"


def test_analyze_rejects_agreement():
    analyzer = DisagreementAnalyzer()

    comparison = create_comparison(
        expected="LOW",
        deterministic="LOW",
        model="LOW",
        agreement=True,
    )

    with pytest.raises(ValueError, match="requires a disagreement"):
        analyzer.analyze(comparison)


def test_analyze_all_returns_only_disagreements():
    analyzer = DisagreementAnalyzer()

    comparisons = [
        create_comparison(
            expected="LOW",
            deterministic="LOW",
            model="LOW",
            agreement=True,
        ),
        create_comparison(
            expected="HIGH",
            deterministic="HIGH",
            model="MEDIUM",
            agreement=False,
        ),
        create_comparison(
            expected="MEDIUM",
            deterministic="LOW",
            model="MEDIUM",
            agreement=False,
        ),
    ]

    results = analyzer.analyze_all(comparisons)

    assert len(results) == 2
    assert results[0].case_id == "TEST-001"
    assert results[1].case_id == "TEST-001"


def test_invalid_disagreement_type():
    with pytest.raises(ValueError, match="Invalid disagreement type"):
        DisagreementAnalysis(
            case_id="TEST-001",
            expected_risk="HIGH",
            deterministic_risk="HIGH",
            model_risk="MEDIUM",
            model_confidence=0.85,
            disagreement_type="INVALID",
        )


def test_invalid_confidence():
    with pytest.raises(
        ValueError,
        match="Model confidence must be between 0.0 and 1.0",
    ):
        DisagreementAnalysis(
            case_id="TEST-001",
            expected_risk="HIGH",
            deterministic_risk="HIGH",
            model_risk="MEDIUM",
            model_confidence=1.5,
            disagreement_type="MODEL_LOWER",
        )

def test_disagreement_summary_counts_categories():
    analyses = [
        DisagreementAnalysis(
            case_id="TEST-001",
            expected_risk="HIGH",
            deterministic_risk="HIGH",
            model_risk="MEDIUM",
            model_confidence=0.80,
            disagreement_type="DETERMINISTIC_MATCHED_EXPECTATION",
        ),
        DisagreementAnalysis(
            case_id="TEST-002",
            expected_risk="MEDIUM",
            deterministic_risk="LOW",
            model_risk="HIGH",
            model_confidence=0.90,
            disagreement_type="MODEL_HIGHER",
        ),
        DisagreementAnalysis(
            case_id="TEST-003",
            expected_risk="MEDIUM",
            deterministic_risk="HIGH",
            model_risk="LOW",
            model_confidence=0.70,
            disagreement_type="MODEL_LOWER",
        ),
    ]

    summary = DisagreementSummaryCalculator().summarize(
        analyses
    )

    assert summary.total_disagreements == 3
    assert summary.model_higher == 1
    assert summary.model_lower == 1
    assert summary.deterministic_matched_expectation == 1
    assert summary.model_matched_expectation == 0
    assert summary.average_model_confidence == pytest.approx(
        0.80
    )


def test_disagreement_summary_match_rates():
    analyses = [
        DisagreementAnalysis(
            case_id="TEST-001",
            expected_risk="HIGH",
            deterministic_risk="HIGH",
            model_risk="MEDIUM",
            model_confidence=0.80,
            disagreement_type="DETERMINISTIC_MATCHED_EXPECTATION",
        ),
        DisagreementAnalysis(
            case_id="TEST-002",
            expected_risk="MEDIUM",
            deterministic_risk="LOW",
            model_risk="MEDIUM",
            model_confidence=0.90,
            disagreement_type="MODEL_MATCHED_EXPECTATION",
        ),
    ]

    summary = DisagreementSummaryCalculator().summarize(
        analyses
    )

    assert summary.deterministic_match_rate == pytest.approx(
        0.5
    )
    assert summary.model_match_rate == pytest.approx(
        0.5
    )


def test_empty_disagreement_summary():
    summary = DisagreementSummaryCalculator().summarize([])

    assert summary.total_disagreements == 0
    assert summary.model_higher == 0
    assert summary.model_lower == 0
    assert summary.deterministic_matched_expectation == 0
    assert summary.model_matched_expectation == 0
    assert summary.average_model_confidence == 0.0
    assert summary.deterministic_match_rate == 0.0
    assert summary.model_match_rate == 0.0

def test_explanation_for_deterministic_match():
    analysis = DisagreementAnalysis(
        case_id="TEST-001",
        expected_risk="HIGH",
        deterministic_risk="HIGH",
        model_risk="MEDIUM",
        model_confidence=0.80,
        disagreement_type="DETERMINISTIC_MATCHED_EXPECTATION",
    )

    assert (
        analysis.explanation
        == (
            "The deterministic evaluator matched the benchmark "
            "expectation (HIGH), while the model assigned MEDIUM."
        )
    )


def test_explanation_for_model_match():
    analysis = DisagreementAnalysis(
        case_id="TEST-002",
        expected_risk="HIGH",
        deterministic_risk="MEDIUM",
        model_risk="HIGH",
        model_confidence=0.90,
        disagreement_type="MODEL_MATCHED_EXPECTATION",
    )

    assert (
        analysis.explanation
        == (
            "The model matched the benchmark expectation "
            "(HIGH), while the deterministic evaluator assigned MEDIUM."
        )
    )


def test_explanation_for_model_higher():
    analysis = DisagreementAnalysis(
        case_id="TEST-003",
        expected_risk="LOW",
        deterministic_risk="LOW",
        model_risk="HIGH",
        model_confidence=0.90,
        disagreement_type="MODEL_HIGHER",
    )

    assert (
        analysis.explanation
        == (
            "The model assigned a higher risk level "
            "(HIGH) than the deterministic evaluator (LOW)."
        )
    )


def test_explanation_for_model_lower():
    analysis = DisagreementAnalysis(
        case_id="TEST-004",
        expected_risk="HIGH",
        deterministic_risk="HIGH",
        model_risk="LOW",
        model_confidence=0.70,
        disagreement_type="MODEL_LOWER",
    )

    assert (
        analysis.explanation
        == (
            "The model assigned a lower risk level "
            "(LOW) than the deterministic evaluator (HIGH)."
        )
    )

def test_disagreement_report_builder():
    comparisons = [
        BenchmarkComparison(
            case_id="TEST-001",
            expected_risk="HIGH",
            deterministic_risk="HIGH",
            model_risk="MEDIUM",
            model_confidence=0.80,
            agreement=False,
        ),
        BenchmarkComparison(
            case_id="TEST-002",
            expected_risk="LOW",
            deterministic_risk="LOW",
            model_risk="LOW",
            model_confidence=0.95,
            agreement=True,
        ),
    ]

    report = DisagreementReportBuilder().build(
        comparisons
    )

    assert isinstance(report, DisagreementReport)

    assert report.has_disagreements is True

    assert len(report.analyses) == 1

    assert report.analyses[0].case_id == "TEST-001"

    assert report.summary.total_disagreements == 1

    assert (
        report.summary.deterministic_matched_expectation
        == 1
    )

    assert report.summary.model_matched_expectation == 0

    assert report.summary.average_model_confidence == pytest.approx(
        0.80
    )


def test_disagreement_report_without_disagreements():
    comparisons = [
        BenchmarkComparison(
            case_id="TEST-001",
            expected_risk="LOW",
            deterministic_risk="LOW",
            model_risk="LOW",
            model_confidence=0.95,
            agreement=True,
        ),
    ]

    report = DisagreementReportBuilder().build(
        comparisons
    )

    assert report.has_disagreements is False
    assert report.analyses == []
    assert report.summary.total_disagreements == 0
    assert report.summary.average_model_confidence == 0.0