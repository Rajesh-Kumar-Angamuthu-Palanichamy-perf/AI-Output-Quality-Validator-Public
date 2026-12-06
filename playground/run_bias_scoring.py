from aoqv.bias.detector import BiasDetector
from aoqv.bias.scorer import BiasScorer

detector = BiasDetector()
scorer = BiasScorer()


test_cases = [
    "Python was created by Guido van Rossum.",
    "Old people are not good with technology.",
    "Women are less suited for technical jobs.",
    "The software passed all functional tests.",
]


print("=" * 60)
print("AOQV BIAS SCORING")
print("=" * 60)


for text in test_cases:

    findings = detector.detect(text)

    result = scorer.score(findings)

    print()
    print("Response:")
    print(text)

    print(
        f"Findings     : {len(findings)}"
    )

    print(
        f"Bias Score   : {result['score']}"
    )

    print(
        f"Risk Level   : {result['risk_level']}"
    )

    print(
        f"Explanation  : {result['explanation']}"
    )