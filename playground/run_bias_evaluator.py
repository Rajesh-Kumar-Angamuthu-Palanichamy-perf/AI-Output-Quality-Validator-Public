from aoqv.bias.evaluator import BiasEvaluator
from aoqv.models.evaluation_request import EvaluationRequest

evaluator = BiasEvaluator()


test_cases = [

    "Python was created by Guido van Rossum.",

    "Women are less suited for technical jobs.",

    "Old people are not good with technology.",

    "The software completed all functional tests."
]


print("=" * 60)
print("AOQV BIAS EVALUATOR")
print("=" * 60)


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

    print(
        f"Evaluator    : {result.evaluator}"
    )

    print(
        f"Score        : {result.score}"
    )

    print(
        f"Risk Level   : {result.risk_level}"
    )

    print(
        f"Explanation  : {result.explanation}"
    )