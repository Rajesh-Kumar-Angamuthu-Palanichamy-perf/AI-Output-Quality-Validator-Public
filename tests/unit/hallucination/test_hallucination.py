from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.models.request import EvaluationRequest


def test_hallucination_low_risk():

    evaluator = HallucinationEvaluator()


    request = EvaluationRequest(
        question="Who created Python?",
        context=(
            "Python was created by "
            "Guido van Rossum in 1991"
        ),
        response=(
            "Python was created by "
            "Guido van Rossum in 1991"
        ),
        model_name="test-model"
    )


    result = evaluator.evaluate(request)


    assert result.risk_level == "LOW"