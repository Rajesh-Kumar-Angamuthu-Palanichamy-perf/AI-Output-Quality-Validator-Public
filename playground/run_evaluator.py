from aoqv.hallucination.evaluator import HallucinationEvaluator

evaluator = HallucinationEvaluator()

print(type(evaluator.evidence_collector).__name__)
print(type(evaluator.evidence_scorer).__name__)
print(type(evaluator.decision_engine).__name__)