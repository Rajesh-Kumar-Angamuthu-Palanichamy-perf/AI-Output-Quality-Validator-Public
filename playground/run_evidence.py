from aoqv.evidence.collector import EvidenceCollector

collector = EvidenceCollector()

evidence = collector.collect(
    "Python is owned by Microsoft.",
    "Python was created by Guido van Rossum."
)

print()

print("Evidence")

print("----------------")

print(evidence)