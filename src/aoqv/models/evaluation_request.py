from dataclasses import dataclass


@dataclass
class EvaluationRequest:
    question: str
    context: str
    response: str
    model_name: str