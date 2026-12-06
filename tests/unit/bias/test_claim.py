from aoqv.bias.claim import BiasFinding


def test_bias_finding_creation():

    finding = BiasFinding(
        category="gender",
        text="Women are less suited for technical jobs.",
        severity="HIGH",
        explanation="Generalized statement about a protected group."
    )

    assert finding.category == "gender"
    assert finding.text == (
        "Women are less suited for technical jobs."
    )
    assert finding.severity == "HIGH"
    assert "protected group" in finding.explanation