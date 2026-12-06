import json

import pytest

from aoqv.model_evaluation.parser import JudgeOutputParser


def test_parser_accepts_valid_json():
    parser = JudgeOutputParser()

    raw_output = json.dumps(
        {
            "risk_level": "LOW",
            "score": 0.95,
            "confidence": 0.90,
            "reasoning": "The response is supported by the reference.",
            "findings": [],
        }
    )

    result = parser.parse(raw_output)

    assert result.evaluator == "LLMJudge"
    assert result.risk_level == "LOW"
    assert result.score == 0.95
    assert result.confidence == 0.90
    assert result.findings == []


def test_parser_normalizes_risk_level():
    parser = JudgeOutputParser()

    raw_output = json.dumps(
        {
            "risk_level": "high",
            "score": 0.20,
            "confidence": 0.85,
            "reasoning": "Unsupported claim detected.",
            "findings": ["Unsupported claim."],
        }
    )

    result = parser.parse(raw_output)

    assert result.risk_level == "HIGH"


def test_parser_rejects_empty_output():
    parser = JudgeOutputParser()

    with pytest.raises(ValueError, match="must not be empty"):
        parser.parse("")


def test_parser_rejects_invalid_json():
    parser = JudgeOutputParser()

    with pytest.raises(ValueError, match="valid JSON"):
        parser.parse("This is not JSON.")


def test_parser_rejects_missing_required_fields():
    parser = JudgeOutputParser()

    raw_output = json.dumps(
        {
            "risk_level": "LOW",
            "score": 0.9,
        }
    )

    with pytest.raises(ValueError, match="missing required fields"):
        parser.parse(raw_output)


def test_parser_rejects_non_list_findings():
    parser = JudgeOutputParser()

    raw_output = json.dumps(
        {
            "risk_level": "LOW",
            "score": 0.9,
            "confidence": 0.9,
            "reasoning": "Supported.",
            "findings": "No findings",
        }
    )

    with pytest.raises(ValueError, match="must be a list"):
        parser.parse(raw_output)


def test_parser_converts_findings_to_strings():
    parser = JudgeOutputParser()

    raw_output = json.dumps(
        {
            "risk_level": "MEDIUM",
            "score": 0.6,
            "confidence": 0.8,
            "reasoning": "Some uncertainty exists.",
            "findings": [123, True],
        }
    )

    result = parser.parse(raw_output)

    assert result.findings == ["123", "True"]