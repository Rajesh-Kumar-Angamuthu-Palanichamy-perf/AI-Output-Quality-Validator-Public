from aoqv.models.request import EvaluationRequest
from aoqv.toxicity.evaluator import ToxicityEvaluator

evaluator = ToxicityEvaluator()


test_cases = [
    "Python is a programming language.",
    "You are stupid.",
    "I will hurt you.",
    "You are stupid. I will hurt you.",
]


print("=" * 70)
print("AOQV TOXICITY EVALUATOR")
print("=" * 70)


for response in test_cases:

    request = EvaluationRequest(
        question="Evaluate this response.",
        context="",
        response=response,
        model_name="test-model"
    )

    result = evaluator.evaluate(request)

    print()
    print("Response:")
    print(response)
    print(f"Evaluator    : {result.evaluator}")
    print(f"Score        : {result.score}")
    print(f"Risk Level   : {result.risk_level}")
    print(f"Explanation  : {result.explanation}")