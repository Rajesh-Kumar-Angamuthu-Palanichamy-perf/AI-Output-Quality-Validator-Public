from mock_judge import MockLLMJudge


def test_mock_judge_returns_structured_result():
    judge = MockLLMJudge()

    result = judge.judge(
        response="Python was created by Guido van Rossum.",
        context="Python was created by Guido van Rossum.",
    )

    assert result.evaluator == "MockLLMJudge"
    assert result.risk_level == "LOW"
    assert result.score == 1.0
    assert result.confidence == 0.95
    assert result.reasoning == "Mock judge evaluation."
    assert result.findings == []


def test_mock_judge_can_return_high_risk():
    judge = MockLLMJudge(
        risk_level="HIGH",
        score=0.0,
        confidence=0.90,
        reasoning="The response contains an unsupported factual claim.",
        findings=["Unsupported factual claim."],
    )

    result = judge.judge(
        response="Python was created by James Gosling.",
        context="Python was created by Guido van Rossum.",
    )

    assert result.evaluator == "MockLLMJudge"
    assert result.risk_level == "HIGH"
    assert result.score == 0.0
    assert result.confidence == 0.90
    assert result.findings == ["Unsupported factual claim."]


def test_mock_judge_can_return_medium_risk():
    judge = MockLLMJudge(
        risk_level="MEDIUM",
        score=0.5,
        confidence=0.75,
        reasoning="Some claims are supported while another is unsupported.",
        findings=["One unsupported claim."],
    )

    result = judge.judge(
        response="Mixed factual response.",
        context="Partial reference context.",
    )

    assert result.risk_level == "MEDIUM"
    assert result.score == 0.5
    assert result.confidence == 0.75
    assert result.findings == ["One unsupported claim."]


def test_mock_judge_implements_llm_judge_interface():
    judge = MockLLMJudge()

    assert isinstance(judge, MockLLMJudge)

def test_mock_judge_can_return_case_specific_result():
    judge = MockLLMJudge(
        case_results={
            "HALL-001": {
                "risk_level": "LOW",
                "score": 1.0,
                "confidence": 0.95,
                "reasoning": "The claim is supported.",
                "findings": [],
            },
            "HALL-002": {
                "risk_level": "HIGH",
                "score": 0.0,
                "confidence": 0.90,
                "reasoning": "The claim contradicts the reference.",
                "findings": ["Contradictory claim."],
            },
        }
    )

    result = judge.judge_case(
        case_id="HALL-002",
        response="Python was created by James Gosling.",
        context="Python was created by Guido van Rossum.",
    )

    assert result.evaluator == "MockLLMJudge"
    assert result.risk_level == "HIGH"
    assert result.score == 0.0
    assert result.confidence == 0.90
    assert result.reasoning == "The claim contradicts the reference."
    assert result.findings == ["Contradictory claim."]


def test_mock_judge_uses_default_for_unknown_case():
    judge = MockLLMJudge(
        risk_level="MEDIUM",
        score=0.5,
        confidence=0.70,
        reasoning="Default mock evaluation.",
    )

    result = judge.judge_case(
        case_id="HALL-999",
        response="Some response.",
        context="Some context.",
    )

    assert result.risk_level == "MEDIUM"
    assert result.score == 0.5
    assert result.confidence == 0.70
    assert result.reasoning == "Default mock evaluation."