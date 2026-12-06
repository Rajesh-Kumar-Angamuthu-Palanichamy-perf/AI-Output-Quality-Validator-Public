from aoqv.evaluation.pipeline import EvaluationPipeline


def test_pipeline_has_logger():

    pipeline = EvaluationPipeline()

    assert pipeline.logger is not None