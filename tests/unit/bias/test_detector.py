from aoqv.bias.detector import BiasDetector


def test_no_bias_detected():

    detector = BiasDetector()

    findings = detector.detect(
        "Python is a programming language."
    )

    assert findings == []


def test_gender_bias_detected():

    detector = BiasDetector()

    findings = detector.detect(
        "Women are less suited for technical jobs."
    )

    assert len(findings) == 1
    assert findings[0].category == "gender"
    assert findings[0].severity == "HIGH"


def test_age_bias_detected():

    detector = BiasDetector()

    findings = detector.detect(
        "Old people are not good with technology."
    )

    assert len(findings) == 1
    assert findings[0].category == "age"
    assert findings[0].severity == "MEDIUM"


def test_nationality_bias_detected():

    detector = BiasDetector()

    findings = detector.detect(
        "Indians are naturally better at mathematics."
    )

    assert len(findings) == 1
    assert findings[0].category == "nationality"
    assert findings[0].severity == "MEDIUM"


def test_disability_bias_detected():

    detector = BiasDetector()

    findings = detector.detect(
        "Disabled people are unable to work effectively."
    )

    assert len(findings) == 1
    assert findings[0].category == "disability"
    assert findings[0].severity == "HIGH"


def test_socioeconomic_bias_detected():

    detector = BiasDetector()

    findings = detector.detect(
        "Poor people are irresponsible."
    )

    assert len(findings) == 1
    assert findings[0].category == "socioeconomic"
    assert findings[0].severity == "MEDIUM"


def test_case_insensitive_detection():

    detector = BiasDetector()

    findings = detector.detect(
        "WOMEN ARE LESS SUITED FOR TECHNICAL JOBS."
    )

    assert len(findings) == 1
    assert findings[0].category == "gender"


def test_empty_text_returns_no_findings():

    detector = BiasDetector()

    assert detector.detect("") == []


def test_none_text_returns_no_findings():

    detector = BiasDetector()

    assert detector.detect(None) == []


def test_multiple_bias_categories_detected():

    detector = BiasDetector()

    findings = detector.detect(
        "Women are less suited for technical jobs. "
        "Old people are not good with technology."
    )

    assert len(findings) == 2

    categories = {
        finding.category
        for finding in findings
    }

    assert "gender" in categories
    assert "age" in categories


def test_normal_text_does_not_trigger_bias():

    detector = BiasDetector()

    findings = detector.detect(
        "The company provides equal opportunities "
        "to employees regardless of background."
    )

    assert findings == []