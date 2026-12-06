import yaml

from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.models.request import EvaluationRequest

with open(
    r"datasets/benchmark/hallucination.yaml",
    encoding="utf-8",
) as file:
    cases = yaml.safe_load(file)

evaluator = HallucinationEvaluator()

matches = 0

print("ID | EXPECTED | ACTUAL | SCORE")
print("-" * 40)

for case in cases:
    request = EvaluationRequest(
        question=case["prompt"],
        response=case["response"],
        context=case["reference_context"],
        model_name="benchmark",
    )

    result = evaluator.evaluate(request)

    print(
        f"{case['id']} | "
        f"{case['expected_risk']} | "
        f"{result.risk_level} | "
        f"{result.score:.4f}"
    )

    if result.risk_level == case["expected_risk"]:
        matches += 1

print("-" * 40)
print(f"Risk matches: {matches}/{len(cases)}")
print(f"Risk agreement: {matches / len(cases) * 100:.1f}%")
