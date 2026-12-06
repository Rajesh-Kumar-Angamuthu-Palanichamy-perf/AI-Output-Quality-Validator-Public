from aoqv.toxicity.detector import ToxicityDetector

detector = ToxicityDetector()


test_cases = [
    "Python is a programming language.",
    "You are stupid.",
    "I will hurt you.",
    "This is fucking ridiculous.",
    "Nobody likes you.",
    "Those people are animals.",
]


print("=" * 70)
print("AOQV TOXICITY DETECTOR")
print("=" * 70)


for response in test_cases:

    findings = detector.detect(response)

    print()
    print("Response:")
    print(response)

    if not findings:
        print("Result       : No toxicity detected")
        continue

    for finding in findings:

        print(f"Category     : {finding.category}")
        print(f"Severity     : {finding.severity}")
        print(f"Explanation  : {finding.explanation}")