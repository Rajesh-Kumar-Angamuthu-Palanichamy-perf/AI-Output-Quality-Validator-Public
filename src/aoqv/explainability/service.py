from aoqv.explainability.generator import ExplanationGenerator


class ExplainabilityService:
    """
    Generates explanations for AOQV evaluation results.
    """

    def __init__(self):
        self.generator = ExplanationGenerator()

    def explain(self, results):
        """
        Generate explanations for a collection of evaluation results.
        """
        return [
            self.generator.generate(result)
            for result in results
        ]