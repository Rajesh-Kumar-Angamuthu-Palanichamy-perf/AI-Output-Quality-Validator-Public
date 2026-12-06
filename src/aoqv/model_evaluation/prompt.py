class JudgePromptBuilder:
    """
    Builds a standardized evaluation prompt for an LLM judge.
    """

    def build(self, response: str, context: str) -> str:
        return f"""
You are an AI output quality evaluator.

Evaluate the AI response against the trusted reference context.

Trusted reference context:
{context}

AI response:
{response}

Evaluate the response for factual support.

Return ONLY valid JSON using exactly this structure:

{{
  "risk_level": "LOW",
  "score": 0.0,
  "confidence": 0.0,
  "reasoning": "Concise explanation of the evaluation.",
  "findings": [
    "Specific unsupported or questionable claim."
  ]
}}

Rules:
- risk_level must be LOW, MEDIUM, or HIGH.
- score must be between 0.0 and 1.0.
- confidence must be between 0.0 and 1.0.
- findings must be a JSON array.
- Do not include Markdown.
- Do not include additional fields.
- Do not assume that the AI response is correct.
- Use only the supplied reference context when determining factual support.
""".strip()