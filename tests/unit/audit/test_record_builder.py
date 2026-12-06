from types import SimpleNamespace

from aoqv.audit.record_builder import AuditRecordBuilder
from aoqv.models.execution_context import ExecutionContext


def test_builder_creates_audit_record():
    request = SimpleNamespace(
        question="What is Python?",
        context="Python is a programming language.",
        response="Python is a programming language.",
        model_name="test-model",
    )

    results = [
        SimpleNamespace(
            evaluator="HallucinationEvaluator",
            findings=[{"category": "hallucination", "severity": "LOW"}],
            metrics=[
                SimpleNamespace(
                    name="support_rate",
                    value=1.0,
                )
            ],
        )
    ]

    governance_decision = SimpleNamespace(
        overall_risk="LOW",
        approved=True,
    )

    record = AuditRecordBuilder().build(
        request=request,
        results=results,
        overall_quality_score=1.0,
        governance_decision=governance_decision,
    )

    assert record.request_id
    assert record.question == "What is Python?"
    assert record.model_name == "test-model"
    assert record.evaluator_names == ["HallucinationEvaluator"]
    assert record.findings == [{"category": "hallucination", "severity": "LOW"}]
    assert record.metrics == {"support_rate": 1.0}
    assert record.overall_risk == "LOW"
    assert record.governance_decision == "APPROVED"
    assert record.overall_quality_score == 1.0


def test_builder_records_rejected_governance_decision():
    request = SimpleNamespace(
        question="Question",
        context="Context",
        response="Response",
        model_name="test-model",
    )

    results = []

    governance_decision = SimpleNamespace(
        overall_risk="HIGH",
        approved=False,
    )

    record = AuditRecordBuilder().build(
        request=request,
        results=results,
        overall_quality_score=0.25,
        governance_decision=governance_decision,
    )

    assert record.governance_decision == "REJECTED"
    assert record.overall_risk == "HIGH"
    assert record.overall_quality_score == 0.25

def test_builder_reuses_execution_context_request_id():
    request = SimpleNamespace(
        question="What is Python?",
        context="Python is a programming language.",
        response="Python is a programming language.",
        model_name="test-model",
    )

    execution_context = ExecutionContext(
        request_id="aoqv-test-request-123",
        model_name="test-model",
    )

    record = AuditRecordBuilder().build(
        request=request,
        results=[],
        overall_quality_score=1.0,
        governance_decision=SimpleNamespace(
            overall_risk="LOW",
            approved=True,
        ),
        execution_context=execution_context,
    )

    assert record.request_id == "aoqv-test-request-123"


def test_builder_combines_findings_and_metrics_from_multiple_evaluators():
    request = SimpleNamespace(
        question="Test question",
        context="Test context",
        response="Test response",
        model_name="test-model",
    )

    results = [
        SimpleNamespace(
            evaluator="HallucinationEvaluator",
            findings=[{"category": "hallucination"}],
            metrics=[SimpleNamespace(name="support_rate", value=0.9)],
        ),
        SimpleNamespace(
            evaluator="BiasEvaluator",
            findings=[{"category": "bias"}],
            metrics=[SimpleNamespace(name="bias_score", value=0.1)],
        ),
    ]

    record = AuditRecordBuilder().build(
        request=request,
        results=results,
        overall_quality_score=0.85,
        governance_decision=SimpleNamespace(
            overall_risk="LOW",
            approved=True,
        ),
    )

    assert record.evaluator_names == [
        "HallucinationEvaluator",
        "BiasEvaluator",
    ]
    assert record.findings == [
        {"category": "hallucination"},
        {"category": "bias"},
    ]
    assert record.metrics == {
        "support_rate": 0.9,
        "bias_score": 0.1,
    }


def test_builder_preserves_execution_metadata():
    from datetime import UTC, datetime

    started_at = datetime(2026, 10, 10, 12, 0, tzinfo=UTC)
    execution_context = ExecutionContext(
        request_id="audit-metadata-001",
        started_at=started_at,
        model_name="test-model",
        evaluator_count=2,
    )

    request = SimpleNamespace(
        question="Test question",
        context="Test context",
        response="Test response",
        model_name="test-model",
    )

    record = AuditRecordBuilder().build(
        request=request,
        results=[
            SimpleNamespace(
                evaluator="HallucinationEvaluator", findings=[], metrics=[]
            ),
            SimpleNamespace(evaluator="BiasEvaluator", findings=[], metrics=[]),
        ],
        overall_quality_score=1.0,
        governance_decision=SimpleNamespace(
            overall_risk="LOW",
            approved=True,
        ),
        execution_context=execution_context,
    )

    assert record.request_id == "audit-metadata-001"
    assert record.started_at == started_at
    assert record.evaluator_count == 2


def test_builder_timestamp_is_not_before_evaluation_start():
    from datetime import UTC, datetime

    started_at = datetime.now(UTC)
    execution_context = ExecutionContext(
        started_at=started_at,
        model_name="test-model",
    )

    request = SimpleNamespace(
        question="Test question",
        context="Test context",
        response="Test response",
        model_name="test-model",
    )

    record = AuditRecordBuilder().build(
        request=request,
        results=[],
        overall_quality_score=1.0,
        governance_decision=SimpleNamespace(
            overall_risk="LOW",
            approved=True,
        ),
        execution_context=execution_context,
    )

    assert record.timestamp >= record.started_at


def test_builder_uses_actual_evaluator_count():
    execution_context = ExecutionContext(
        model_name="test-model",
        evaluator_count=99,
    )

    request = SimpleNamespace(
        question="Test question",
        context="Test context",
        response="Test response",
        model_name="test-model",
    )

    results = [
        SimpleNamespace(evaluator="HallucinationEvaluator", findings=[], metrics=[]),
        SimpleNamespace(evaluator="BiasEvaluator", findings=[], metrics=[]),
    ]

    record = AuditRecordBuilder().build(
        request=request,
        results=results,
        overall_quality_score=1.0,
        governance_decision=SimpleNamespace(
            overall_risk="LOW",
            approved=True,
        ),
        execution_context=execution_context,
    )

    assert record.evaluator_count == 2
