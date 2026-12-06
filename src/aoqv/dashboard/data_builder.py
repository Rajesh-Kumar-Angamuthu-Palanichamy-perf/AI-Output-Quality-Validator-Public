from aoqv.dashboard.dashboard_data import (
    DashboardData,
    DashboardEvaluatorResult,
)


class DashboardDataBuilder:
    """
    Converts AOQV explainability and governance results
    into dashboard-ready data.
    """

    def build(
        self,
        report,
        evaluation_results=None,
        overall_quality_score=0.0,
    ) -> DashboardData:

        evaluation_results = list(
            evaluation_results or []
        )

        metrics_by_evaluator = {}

        for result in evaluation_results:
            evaluator = getattr(
                result,
                "evaluator",
                "",
            )

            metrics = getattr(
                result,
                "metrics",
                [],
            ) or []

            metrics_by_evaluator[evaluator] = [
                {
                    "name": metric.name,
                    "value": metric.value,
                    "unit": metric.unit,
                    "description": metric.description,
                    "evaluator": metric.evaluator,
                }
                for metric in metrics
            ]

        evaluator_results = []

        for explanation in report.evaluator_explanations:

            evaluator = explanation.evaluator

            evaluator_results.append(
                DashboardEvaluatorResult(
                    evaluator=evaluator,
                    score=explanation.score,
                    risk_level=explanation.risk_level,
                    summary=explanation.summary,
                    reason=explanation.reason,
                    recommendation=explanation.recommendation,
                    findings=list(
                        getattr(
                            explanation,
                            "findings",
                            [],
                        )
                        or []
                    ),
                    metrics=metrics_by_evaluator.get(
                        evaluator,
                        [],
                    ),
                )
            )

        governance = report.governance_explanation

        return DashboardData(
            approved=report.approved,
            overall_risk=report.overall_risk,
            evaluator_results=evaluator_results,
            failed_policies=list(
                getattr(
                    governance,
                    "failed_policies",
                    [],
                )
                or []
            ),
            recommendations=list(
                report.recommendations
            ),
            governance_summary=getattr(
                governance,
                "summary",
                "",
            ),
            governance_reason=getattr(
                governance,
                "reason",
                "",
            ),
            overall_quality_score=overall_quality_score,
        )