from datetime import UTC, datetime

from aoqv.governance.result import GovernanceDecision
from aoqv.models.audit_record import AuditRecord
from aoqv.models.evaluation_result import EvaluationResult
from aoqv.models.execution_context import ExecutionContext
from aoqv.models.request import EvaluationRequest


class AuditRecordBuilder:
    """Build an audit record from an AOQV evaluation execution."""

    def build(
        self,
        request: EvaluationRequest,
        results: list[EvaluationResult],
        overall_quality_score: float,
        governance_decision: GovernanceDecision,
        execution_context: ExecutionContext | None = None,
    ) -> AuditRecord:
        if execution_context is None:
            execution_context = ExecutionContext(
                model_name=request.model_name,
            )

        evaluator_names = [
            result.evaluator
            for result in results
        ]

        findings = []
        for result in results:
            findings.extend(result.findings)

        metrics = {}
        for result in results:
            for metric in result.metrics:
                metrics[metric.name] = metric.value

        return AuditRecord(
            request_id=execution_context.request_id,
            timestamp=datetime.now(UTC),
            question=request.question,
            context=request.context,
            response=request.response,
            model_name=request.model_name,
            evaluator_names=evaluator_names,
            findings=findings,
            metrics=metrics,
            overall_risk=governance_decision.overall_risk,
            governance_decision=(
                "APPROVED"
                if governance_decision.approved
                else "REJECTED"
            ),
            overall_quality_score=overall_quality_score,
            started_at=execution_context.started_at,
            evaluator_count=len(results),
        )
