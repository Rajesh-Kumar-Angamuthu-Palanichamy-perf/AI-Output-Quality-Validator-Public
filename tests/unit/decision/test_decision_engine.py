from aoqv.decision.engine import DecisionEngine


def test_low_risk():

    engine = DecisionEngine()

    result = engine.decide(0.95)

    assert result.risk_level == "LOW"


def test_medium_risk():

    engine = DecisionEngine()

    result = engine.decide(0.65)

    assert result.risk_level == "MEDIUM"


def test_high_risk():

    engine = DecisionEngine()

    result = engine.decide(0.20)

    assert result.risk_level == "HIGH"