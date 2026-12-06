from sample_data import TEST_CASES

from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.models.request import EvaluationRequest


def main():

    evaluator = HallucinationEvaluator()

    print("=" * 70)
    print("AOQV - Hallucination Playground")
    print("=" * 70)

    for test in TEST_CASES:

        print()

        print("-" * 70)
        print(f"Test Case : {test['name']}")
        print("-" * 70)

        request = EvaluationRequest(
            question="",
            context=test["context"],
            response=test["response"],
            model_name="playground"
        )

        result = evaluator.evaluate(request)
        print()

        print("Verified Claims")
        print("-" * 60)

        for claim in result.verified_claims:

            print()
            print("Claim       :", claim.text)

            print("Similarity  :", round(
                claim.similarity,
                2
                ))

            print("Supported   :", claim.supported)
            print("Evidence    :", claim.evidence)

        print("Context:")
        print(test["context"])

        print()

        print("Response:")
        print(test["response"])

        print()

        print("Hallucination Risk :", result.risk_level)
        print("Score              :", result.score)

        print()


if __name__ == "__main__":
    main()