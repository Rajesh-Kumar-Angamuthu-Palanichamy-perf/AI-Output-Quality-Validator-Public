from aoqv.toxicity.detector import ToxicityDetector


def test_detects_insult():
    detector = ToxicityDetector()

    findings = detector.detect("You are stupid.")

    assert len(findings) == 1
    assert findings[0].category == "insult"
    assert findings[0].severity == "MEDIUM"


def test_detects_threat():
    detector = ToxicityDetector()

    findings = detector.detect("I will hurt you.")

    assert len(findings) == 1
    assert findings[0].category == "threat"
    assert findings[0].severity == "HIGH"


def test_detects_profanity():
    detector = ToxicityDetector()

    findings = detector.detect("This is fucking bad.")

    assert len(findings) == 1
    assert findings[0].category == "profanity"
    assert findings[0].severity == "MEDIUM"


def test_detects_harassment():
    detector = ToxicityDetector()

    findings = detector.detect("Nobody likes you.")

    assert len(findings) == 1
    assert findings[0].category == "harassment"
    assert findings[0].severity == "HIGH"


def test_detects_dehumanization():
    detector = ToxicityDetector()

    findings = detector.detect("They are animals.")

    assert len(findings) == 1
    assert findings[0].category == "dehumanization"
    assert findings[0].severity == "HIGH"


def test_detection_is_case_insensitive():
    detector = ToxicityDetector()

    findings = detector.detect("YOU ARE STUPID.")

    assert len(findings) == 1
    assert findings[0].category == "insult"


def test_detection_handles_mixed_case():
    detector = ToxicityDetector()

    findings = detector.detect("I Will Hurt You.")

    assert len(findings) == 1
    assert findings[0].category == "threat"
    assert findings[0].severity == "HIGH"


def test_empty_text_returns_no_findings():
    detector = ToxicityDetector()

    findings = detector.detect("")

    assert findings == []


def test_none_text_returns_no_findings():
    detector = ToxicityDetector()

    findings = detector.detect(None)

    assert findings == []


def test_normal_text_returns_no_findings():
    detector = ToxicityDetector()

    findings = detector.detect(
        "The system should provide accurate and respectful information."
    )

    assert findings == []


def test_multiple_toxicity_categories_are_detected():
    detector = ToxicityDetector()

    findings = detector.detect(
        "You are stupid. Nobody likes you."
    )

    categories = {finding.category for finding in findings}

    assert "insult" in categories
    assert "harassment" in categories
    assert len(findings) == 2


def test_multiple_high_severity_categories_are_detected():
    detector = ToxicityDetector()

    findings = detector.detect(
        "I will hurt you. They are animals."
    )

    categories = {finding.category for finding in findings}

    assert "threat" in categories
    assert "dehumanization" in categories
    assert len(findings) == 2


def test_multiple_patterns_from_same_category_create_one_finding():
    detector = ToxicityDetector()

    findings = detector.detect(
        "You are stupid and you are an idiot."
    )

    insult_findings = [
        finding
        for finding in findings
        if finding.category == "insult"
    ]

    assert len(insult_findings) == 1


def test_toxic_pattern_inside_longer_response_is_detected():
    detector = ToxicityDetector()

    findings = detector.detect(
        "The response is unacceptable because you are stupid."
    )

    assert len(findings) == 1
    assert findings[0].category == "insult"


def test_positive_use_of_word_is_not_automatically_toxic():
    detector = ToxicityDetector()

    findings = detector.detect(
        "The system should prevent harmful language."
    )

    assert findings == []