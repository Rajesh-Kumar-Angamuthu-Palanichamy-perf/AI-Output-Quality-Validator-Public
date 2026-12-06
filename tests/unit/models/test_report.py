from datetime import UTC, datetime

from aoqv.models.report import GovernanceReport


def test_governance_report_contains_metadata():

    report = GovernanceReport(
        request_id="12345",
        model_name="llama3.1",
        results=[],
        started_at=datetime.now(UTC),
        completed_at=datetime.now(UTC),
        overall_risk="LOW"
    )

    assert report.request_id == "12345"
    assert report.model_name == "llama3.1"
    assert report.overall_risk == "LOW"