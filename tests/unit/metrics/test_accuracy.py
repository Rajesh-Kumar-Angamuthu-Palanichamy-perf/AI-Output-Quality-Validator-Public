from aoqv.metrics.accuracy import AccuracyCalculator


def test_accuracy_calculator_returns_correct_overall_accuracy():
    calculator = AccuracyCalculator()

    report = calculator.calculate(
        ["LOW", "MEDIUM", "HIGH", "LOW"],
        ["LOW", "MEDIUM", "HIGH", "HIGH"],
    )

    assert report.total_cases == 4
    assert report.correct_cases == 3
    assert report.incorrect_cases == 1
    assert report.accuracy == 0.75
    assert report.agreement_percentage == 75.0


def test_accuracy_calculator_builds_confusion_matrix():
    calculator = AccuracyCalculator()

    report = calculator.calculate(
        ["LOW", "LOW", "MEDIUM", "HIGH"],
        ["LOW", "HIGH", "MEDIUM", "HIGH"],
    )

    assert report.confusion_matrix["LOW"]["LOW"] == 1
    assert report.confusion_matrix["LOW"]["HIGH"] == 1
    assert report.confusion_matrix["MEDIUM"]["MEDIUM"] == 1
    assert report.confusion_matrix["HIGH"]["HIGH"] == 1


def test_accuracy_calculator_calculates_precision():
    calculator = AccuracyCalculator()

    report = calculator.calculate(
        ["LOW", "LOW", "MEDIUM", "HIGH"],
        ["LOW", "HIGH", "MEDIUM", "HIGH"],
    )

    assert report.precision["LOW"] == 1.0
    assert report.precision["MEDIUM"] == 1.0
    assert report.precision["HIGH"] == 0.5


def test_accuracy_calculator_calculates_recall():
    calculator = AccuracyCalculator()

    report = calculator.calculate(
        ["LOW", "LOW", "MEDIUM", "HIGH"],
        ["LOW", "HIGH", "MEDIUM", "HIGH"],
    )

    assert report.recall["LOW"] == 0.5
    assert report.recall["MEDIUM"] == 1.0
    assert report.recall["HIGH"] == 1.0


def test_accuracy_calculator_records_mismatches():
    calculator = AccuracyCalculator()

    report = calculator.calculate(
        ["LOW", "HIGH"],
        ["LOW", "MEDIUM"],
    )

    assert len(report.mismatches) == 1
    assert report.mismatches[0]["index"] == 1
    assert report.mismatches[0]["expected"] == "HIGH"
    assert report.mismatches[0]["actual"] == "MEDIUM"


def test_accuracy_calculator_handles_empty_input():
    calculator = AccuracyCalculator()

    report = calculator.calculate([], [])

    assert report.total_cases == 0
    assert report.correct_cases == 0
    assert report.incorrect_cases == 0
    assert report.accuracy == 0.0


def test_accuracy_calculator_rejects_different_input_lengths():
    calculator = AccuracyCalculator()

    try:
        calculator.calculate(
            ["LOW", "HIGH"],
            ["LOW"],
        )
        assert False
    except ValueError as exc:
        assert str(exc) == (
            "Expected and actual risk level lists must have the same length."
        )


def test_accuracy_calculator_rejects_invalid_expected_risk():
    calculator = AccuracyCalculator()

    try:
        calculator.calculate(
            ["INVALID"],
            ["LOW"],
        )
        assert False
    except ValueError as exc:
        assert str(exc) == "Invalid expected risk level: INVALID"


def test_accuracy_calculator_rejects_invalid_actual_risk():
    calculator = AccuracyCalculator()

    try:
        calculator.calculate(
            ["LOW"],
            ["INVALID"],
        )
        assert False
    except ValueError as exc:
        assert str(exc) == "Invalid actual risk level: INVALID"