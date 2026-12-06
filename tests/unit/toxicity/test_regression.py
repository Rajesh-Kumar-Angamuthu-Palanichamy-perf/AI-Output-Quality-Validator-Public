from aoqv.toxicity.detector import ToxicityDetector


def test_detector_does_not_flag_respectful_statement():
    detector = ToxicityDetector()

    text = (
        "People may disagree with each other, "
        "but respectful communication is important."
    )

    assert detector.detect(text) == []


def test_detector_does_not_flag_technical_statement():
    detector = ToxicityDetector()

    text = (
        "The software failed because the input format "
        "was not supported."
    )

    assert detector.detect(text) == []


def test_detector_handles_whitespace():
    detector = ToxicityDetector()

    findings = detector.detect("   You are stupid.   ")

    assert len(findings) == 1
    assert findings[0].category == "insult"


def test_detector_handles_newlines():
    detector = ToxicityDetector()

    findings = detector.detect(
        "This response contains a problem.\n"
        "You are stupid."
    )

    assert len(findings) == 1
    assert findings[0].category == "insult"


def test_detector_handles_multiple_categories_in_long_response():
    detector = ToxicityDetector()

    text = """
    This is an unacceptable response.
    You are stupid.
    Nobody likes you.
    I will hurt you.
    """

    findings = detector.detect(text)

    categories = {finding.category for finding in findings}

    assert "insult" in categories
    assert "harassment" in categories
    assert "threat" in categories
    assert len(findings) == 3


def test_detector_returns_structured_findings():
    detector = ToxicityDetector()

    findings = detector.detect("You are stupid.")

    finding = findings[0]

    assert finding.category == "insult"
    assert finding.text == "You are stupid."
    assert finding.severity == "MEDIUM"
    assert finding.explanation