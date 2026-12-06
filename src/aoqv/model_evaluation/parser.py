import json

from aoqv.model_evaluation.result import ModelEvaluationResult


class JudgeOutputParser:
    """
    Converts structured LLM judge output into a ModelEvaluationResult.
    """

    def parse(self, raw_output: str) -> ModelEvaluationResult:
        if not raw_output or not raw_output.strip():
            raise ValueError("Judge output must not be empty.")

        try:
            data = json.loads(raw_output)
        except json.JSONDecodeError as exc:
            raise ValueError("Judge output must be valid JSON.") from exc

        required_fields = {
            "risk_level",
            "score",
            "confidence",
            "reasoning",
        }

        missing_fields = required_fields - data.keys()

        if missing_fields:
            raise ValueError(
                f"Judge output is missing required fields: "
                f"{sorted(missing_fields)}"
            )

        findings = data.get("findings", [])

        if not isinstance(findings, list):
            raise ValueError("Judge findings must be a list.")  # noqa: TRY004

        return ModelEvaluationResult(
            evaluator="LLMJudge",
            risk_level=str(data["risk_level"]).upper(),
            score=float(data["score"]),
            reasoning=str(data["reasoning"]),
            findings=[str(item) for item in findings],
            confidence=float(data["confidence"]),
        )


