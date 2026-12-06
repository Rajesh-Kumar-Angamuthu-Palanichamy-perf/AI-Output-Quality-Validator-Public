from aoqv.toxicity.detector import ToxicityDetector
from aoqv.toxicity.scorer import ToxicityScorer

detector = ToxicityDetector()
scorer = ToxicityScorer()


test_cases = [
    "Python is a programming language.",
    "You are stupid.",
    "I will hurt you.",
    "You are stupid. I will hurt you.",
]


print("=" * 70)
print("AOQV TOXICITY SCORING")
print("=" * 70)


for response in test_cases:

    findings = detector.detect(response)

    result = scorer.score(findings)

    print()
    print("Response:")
    print(response)
    print()
    print(f"Score        : {result['score']}")
    print(f"Risk Level   : {result['risk_level']}")
    print(f"Explanation  : {result['explanation']}")