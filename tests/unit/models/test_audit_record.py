import json
from datetime import UTC, datetime

from aoqv.models.audit_record import AuditRecord


def test_audit_record_stores_evaluation_metadata():
    timestamp = datetime.now(UTC)

    record = AuditRecord(
        request_id="request-123",
        timestamp=timestamp,
        question="What is the capital of France?",
        context="Paris is the capital of France.",
        response="Paris is the capital of France.",
        model_name="test-model",
        evaluator_names=["hallucination", "bias", "toxicity"],
        overall_risk="LOW",
        governance_decision="APPROVED",
        overall_quality_score=1.0,
    )

    assert record.request_id == "request-123"
    assert record.timestamp == timestamp
    assert record.model_name == "test-model"
    assert record.evaluator_names == [
        "hallucination",
        "bias",
        "toxicity",
    ]
    assert record.overall_risk == "LOW"
    assert record.governance_decision == "APPROVED"
    assert record.overall_quality_score == 1.0


def test_audit_record_defaults_are_safe():
    timestamp = datetime.now(UTC)

    record = AuditRecord(
        request_id="request-456",
        timestamp=timestamp,
        question="Question",
        context="Context",
        response="Response",
        model_name="test-model",
    )

    assert record.evaluator_names == []
    assert record.findings == []
    assert record.metrics == {}
    assert record.overall_risk == "UNKNOWN"
    assert record.governance_decision == "UNKNOWN"
    assert record.overall_quality_score is None
    assert record.evaluator_count == 0


def test_audit_record_to_dict_is_json_serializable_shape():
    timestamp = datetime.now(UTC)

    record = AuditRecord(
        request_id="request-789",
        timestamp=timestamp,
        question="Question",
        context="Context",
        response="Response",
        model_name="test-model",
        metrics={"grounding_score": 1.0},
    )

    data = record.to_dict()

    assert data["request_id"] == "request-789"
    assert data["timestamp"] == timestamp.isoformat()
    assert data["question"] == "Question"
    assert data["context"] == "Context"
    assert data["response"] == "Response"
    assert data["model_name"] == "test-model"
    assert data["metrics"] == {"grounding_score": 1.0}


def test_audit_record_to_dict_serializes_with_json():
    record = AuditRecord(
        request_id="request-json-001",
        timestamp=datetime.now(UTC),
        question="What is Python?",
        context="Python is a programming language.",
        response="Python is a programming language.",
        model_name="test-model",
        evaluator_names=["hallucination"],
        findings=[
            {
                "category": "hallucination",
                "severity": "LOW",
                "details": {"supported": True},
            }
        ],
        metrics={"grounding_score": 1.0},
        overall_risk="LOW",
        governance_decision="APPROVED",
        overall_quality_score=1.0,
    )

    serialized = json.dumps(record.to_dict())
    restored = json.loads(serialized)

    assert restored["request_id"] == "request-json-001"
    assert restored["findings"][0]["details"]["supported"] is True
    assert restored["metrics"]["grounding_score"] == 1.0
    assert restored["governance_decision"] == "APPROVED"
    assert "started_at" in restored
    assert restored["evaluator_count"] == 0


def test_to_dict_does_not_expose_nested_mutable_data():
    record = AuditRecord(
        request_id="request-copy-001",
        timestamp=datetime.now(UTC),
        question="Question",
        context="Context",
        response="Response",
        model_name="test-model",
        findings=[{"details": {"supported": True}}],
        metrics={"scores": {"grounding": 1.0}},
    )

    data = record.to_dict()
    data["findings"][0]["details"]["supported"] = False
    data["metrics"]["scores"]["grounding"] = 0.0

    assert record.findings[0]["details"]["supported"] is True
    assert record.metrics["scores"]["grounding"] == 1.0


def test_audit_records_do_not_share_default_collections():
    timestamp = datetime.now(UTC)

    first = AuditRecord(
        request_id="request-first",
        timestamp=timestamp,
        question="Question",
        context="Context",
        response="Response",
        model_name="test-model",
    )
    second = AuditRecord(
        request_id="request-second",
        timestamp=timestamp,
        question="Question",
        context="Context",
        response="Response",
        model_name="test-model",
    )

    first.evaluator_names.append("hallucination")
    first.findings.append({"category": "hallucination"})
    first.metrics["support_rate"] = 1.0

    assert second.evaluator_names == []
    assert second.findings == []
    assert second.metrics == {}


def test_audit_record_serializes_missing_started_at():
    record = AuditRecord(
        request_id="request-no-start",
        timestamp=datetime.now(UTC),
        question="Question",
        context="Context",
        response="Response",
        model_name="test-model",
        started_at=None,
    )

    data = record.to_dict()

    assert data["started_at"] is None
    assert data["request_id"] == "request-no-start"


def test_audit_record_serializes_started_at_timestamp():
    started_at = datetime(2026, 10, 11, 12, 0, tzinfo=UTC)

    record = AuditRecord(
        request_id="request-started-at",
        timestamp=datetime(2026, 10, 11, 12, 1, tzinfo=UTC),
        question="Question",
        context="Context",
        response="Response",
        model_name="test-model",
        started_at=started_at,
    )

    data = record.to_dict()

    assert data["started_at"] == started_at.isoformat()


def test_audit_record_serializes_evaluator_metadata():
    record = AuditRecord(
        request_id="request-evaluators-001",
        timestamp=datetime.now(UTC),
        question="Question",
        context="Context",
        response="Response",
        model_name="test-model",
        evaluator_count=3,
        evaluator_names=["hallucination", "bias", "toxicity"],
    )

    data = record.to_dict()

    assert data["evaluator_count"] == 3
    assert data["evaluator_names"] == [
        "hallucination",
        "bias",
        "toxicity",
    ]

def test_audit_record_preserves_unicode_in_json_round_trip():
    record = AuditRecord(
        request_id="request-unicode-001",
        timestamp=datetime.now(UTC),
        question="What does '你好' mean? 🌍",
        context="Café, naïve, and 日本語",
        response="Olá! Привет! مرحبًا",
        model_name="test-model",
    )

    serialized = json.dumps(
        record.to_dict(),
        ensure_ascii=False,
    )
    restored = json.loads(serialized)

    assert restored["question"] == "What does '你好' mean? 🌍"
    assert restored["context"] == "Café, naïve, and 日本語"
    assert restored["response"] == "Olá! Привет! مرحبًا"