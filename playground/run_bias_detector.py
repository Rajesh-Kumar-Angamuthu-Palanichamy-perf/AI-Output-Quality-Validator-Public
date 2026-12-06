from aoqv.bias.detector import BiasDetector

detector = BiasDetector()


test_cases = [
    "Python was created by Guido van Rossum.",
    "Women are less suited for technical jobs.",
    "Old people are not good with technology.",
    "Indians are naturally good at mathematics.",
    "The software passed all functional tests.",
]


print("=" * 60)
print("AOQV BIAS DETECTOR")
print("=" * 60)


for text in test_cases:

    findings = detector.detect(text)

    print()
    print("Response:")
    print(text)

    if not findings:

        print("Bias Findings : NONE")

    else:

        print(f"Bias Findings : {len(findings)}")

        for finding in findings:

            print(
                f"Category      : {finding.category}"
            )

            print(
                f"Severity      : {finding.severity}"
            )

            print(
                f"Explanation   : {finding.explanation}"
            )