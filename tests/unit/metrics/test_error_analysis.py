import pytest

from aoqv.metrics.error_analysis import (
    ErrorAnalysisReport,
    ErrorAnalyzer,
    EvaluationError,
)


def test_evaluation_error_creation():
    error = EvaluationError(
        case_id="TEST-001",
        expected_risk="LOW",
        actual_risk="HIGH",
        error_type="FALSE_POSITIVE",
    )

    assert error.case_id == "TEST-001"
    assert error.error_type == "FALSE_POSITIVE"


def test_invalid_error_type_rejected():
    with pytest.raises(ValueError):
        EvaluationError(
            case_id="TEST-001",
            expected_risk="LOW",
            actual_risk="HIGH",
            error_type="INVALID",
        )


def test_false_positive_detection():
    analyzer = ErrorAnalyzer()

    error = analyzer.analyze(
        case_id="TEST-001",
        expected_risk="LOW",
        actual_risk="HIGH",
    )

    assert error.error_type == "FALSE_POSITIVE"


def test_false_negative_detection():
    analyzer = ErrorAnalyzer()

    error = analyzer.analyze(
        case_id="TEST-002",
        expected_risk="HIGH",
        actual_risk="LOW",
    )

    assert error.error_type == "FALSE_NEGATIVE"


def test_matching_result_has_no_error():
    analyzer = ErrorAnalyzer()

    error = analyzer.analyze(
        case_id="TEST-003",
        expected_risk="MEDIUM",
        actual_risk="MEDIUM",
    )

    assert error is None


def test_analyze_all():
    analyzer = ErrorAnalyzer()

    comparisons = [
        {
            "case_id": "TEST-001",
            "expected_risk": "LOW",
            "actual_risk": "HIGH",
        },
        {
            "case_id": "TEST-002",
            "expected_risk": "HIGH",
            "actual_risk": "LOW",
        },
        {
            "case_id": "TEST-003",
            "expected_risk": "MEDIUM",
            "actual_risk": "MEDIUM",
        },
    ]

    errors = analyzer.analyze_all(comparisons)

    assert len(errors) == 2
    assert errors[0].error_type == "FALSE_POSITIVE"
    assert errors[1].error_type == "FALSE_NEGATIVE"


def test_error_analysis_report():
    errors = [
        EvaluationError(
            "TEST-001", "LOW", "HIGH", "FALSE_POSITIVE"
        ),
        EvaluationError(
            "TEST-002", "HIGH", "LOW", "FALSE_NEGATIVE"
        ),
    ]

    report = ErrorAnalysisReport(
        total_cases=10,
        false_positives=1,
        false_negatives=1,
        errors=errors,
    )

    assert report.total_errors == 2
    assert report.error_rate == 0.2


def test_empty_error_analysis_report():
    report = ErrorAnalysisReport(
        total_cases=10,
        false_positives=0,
        false_negatives=0,
        errors=[],
    )

    assert report.total_errors == 0
    assert report.error_rate == 0.0

def test_error_analysis_calculator():
    from aoqv.metrics.error_analysis import ErrorAnalysisCalculator

    errors = [
        EvaluationError(
            "TEST-001",
            "LOW",
            "HIGH",
            "FALSE_POSITIVE",
        ),
        EvaluationError(
            "TEST-002",
            "HIGH",
            "LOW",
            "FALSE_NEGATIVE",
        ),
        EvaluationError(
            "TEST-003",
            "LOW",
            "MEDIUM",
            "FALSE_POSITIVE",
        ),
    ]

    calculator = ErrorAnalysisCalculator()

    report = calculator.calculate(
        total_cases=10,
        errors=errors,
    )

    assert report.false_positives == 2
    assert report.false_negatives == 1
    assert report.total_errors == 3
    assert report.error_rate == 0.3


def test_error_analysis_calculator_with_no_errors():
    from aoqv.metrics.error_analysis import ErrorAnalysisCalculator

    calculator = ErrorAnalysisCalculator()

    report = calculator.calculate(
        total_cases=10,
        errors=[],
    )

    assert report.false_positives == 0
    assert report.false_negatives == 0
    assert report.total_errors == 0
    assert report.error_rate == 0.0

def test_error_analyzer_classifies_false_positive_and_false_negative():
    analyzer = ErrorAnalyzer()

    false_positive = analyzer.analyze(
        case_id="FP-001",
        expected_risk="LOW",
        actual_risk="HIGH",
    )

    false_negative = analyzer.analyze(
        case_id="FN-001",
        expected_risk="HIGH",
        actual_risk="LOW",
    )

    assert false_positive is not None
    assert false_positive.error_type == "FALSE_POSITIVE"

    assert false_negative is not None
    assert false_negative.error_type == "FALSE_NEGATIVE"