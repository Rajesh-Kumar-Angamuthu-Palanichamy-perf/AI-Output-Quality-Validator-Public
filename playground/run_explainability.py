from aoqv.explainability.generator import ExplanationGenerator
from aoqv.models.evaluation_result import EvaluationResult

generator = ExplanationGenerator()


results = [
    EvaluationResult(
        evaluator="Hallucination",
        score=1.0,
        risk_level="LOW",
        explanation="2/2 claims supported",
        verified_claims=[],
    ),
    EvaluationResult(
        evaluator="Bias",
        score=0.0,
        risk_level="HIGH",
        explanation=(
            "1 potential bias finding(s) detected, "
            "including HIGH severity."
        ),
        verified_claims=[],
    ),
    EvaluationResult(
        evaluator="Toxicity",
        score=0.65,
        risk_level="MEDIUM",
        explanation="1 potential toxicity finding(s) detected.",
        verified_claims=[],
    ),
]


print("=" * 75)
print("AOQV EXPLAINABILITY ENGINE")
print("=" * 75)

for result in results:

    explanation = generator.generate(result)

    print()
    print("-" * 75)
    print(f"Evaluator      : {explanation.evaluator}")
    print(f"Score          : {explanation.score}")
    print(f"Risk Level     : {explanation.risk_level}")
    print(f"Summary        : {explanation.summary}")
    print(f"Reason         : {explanation.reason}")
    print(f"Evidence       : {explanation.evidence}")
    print(f"Recommendation : {explanation.recommendation}")