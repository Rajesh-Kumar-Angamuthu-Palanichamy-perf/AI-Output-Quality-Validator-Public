from aoqv.toxicity.claim import ToxicityFinding


def test_toxicity_finding_creation():

    finding = ToxicityFinding(
        category="insult",
        text="This is an insulting statement.",
        severity="MEDIUM",
        explanation="Potential insulting language detected."
    )

    assert finding.category == "insult"
    assert finding.text == "This is an insulting statement."
    assert finding.severity == "MEDIUM"
    assert finding.explanation == "Potential insulting language detected."