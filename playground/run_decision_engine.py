from aoqv.decision.engine import DecisionEngine

engine = DecisionEngine()

scores = [0.95, 0.82, 0.65, 0.40, 0.10]

for score in scores:

    decision = engine.decide(score)

    print(
        score,
        decision.risk_level,
        decision.confidence
    )