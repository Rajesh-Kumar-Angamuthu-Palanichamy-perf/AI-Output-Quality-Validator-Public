
import json
import sys
from pathlib import Path

import streamlit as st

# -------------------------------------------------------------------
# Make AOQV source package available when Streamlit runs this file.
# -------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"

if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))


from aoqv.audit.record_builder import AuditRecordBuilder
from aoqv.bias.evaluator import BiasEvaluator
from aoqv.dashboard.data_builder import DashboardDataBuilder
from aoqv.evaluation.pipeline import EvaluationPipeline
from aoqv.explainability.governance_generator import (
    GovernanceExplanationGenerator,
)
from aoqv.explainability.report_generator import (
    ExplainabilityReportGenerator,
)
from aoqv.explainability.service import ExplainabilityService
from aoqv.governance.engine import GovernanceEngine
from aoqv.governance.policy import GovernancePolicy
from aoqv.hallucination.evaluator import HallucinationEvaluator
from aoqv.metrics.benchmark_history_store import BenchmarkHistoryStore
from aoqv.metrics.benchmark_reliability import BenchmarkReliabilityRunner
from aoqv.metrics.benchmark_threshold_loader import BenchmarkThresholdLoader
from aoqv.metrics.benchmark_trend import BenchmarkTrendCalculator
from aoqv.metrics.quality import QualityScoreAggregator
from aoqv.models.execution_context import ExecutionContext
from aoqv.models.request import EvaluationRequest
from aoqv.toxicity.evaluator import ToxicityEvaluator

# -------------------------------------------------------------------
# Page configuration
# -------------------------------------------------------------------

st.set_page_config(
    page_title="AOQV Governance Dashboard",
    page_icon="ðŸ›¡ï¸",
    layout="wide",
)


# -------------------------------------------------------------------
# Risk display helper
# -------------------------------------------------------------------

def display_risk_badge(risk_level):
    """
    Display a consistent visual risk indicator.
    """

    if risk_level == "LOW":
        st.success("ðŸŸ¢ LOW RISK")

    elif risk_level == "MEDIUM":
        st.warning("ðŸŸ¡ MEDIUM RISK")

    else:
        st.error("ðŸ”´ HIGH RISK")


# -------------------------------------------------------------------
# AOQV evaluation
# -------------------------------------------------------------------

def evaluate_response(
    question,
    context,
    response,
    model_name,
):
    """
    Run the complete AOQV evaluation pipeline.
    """

    execution_context = ExecutionContext(
        model_name=model_name,
    )

    # ---------------------------------------------------------------
    # Evaluation pipeline
    # ---------------------------------------------------------------

    pipeline = EvaluationPipeline()

    pipeline.register(
        HallucinationEvaluator()
    )

    pipeline.register(
        BiasEvaluator()
    )

    pipeline.register(
        ToxicityEvaluator()
    )

    # ---------------------------------------------------------------
    # Evaluation request
    # ---------------------------------------------------------------

    request = EvaluationRequest(
        question=question,
        context=context,
        response=response,
        model_name=model_name,
    )

    # ---------------------------------------------------------------
    # Run evaluators
    # ---------------------------------------------------------------

    results = pipeline.run(request)
    execution_context.evaluator_count = len(results)

    quality_aggregator = QualityScoreAggregator()

    overall_quality_metric = quality_aggregator.calculate(
        results
    )

    overall_quality_score = overall_quality_metric.value

    # ---------------------------------------------------------------
    # Generate evaluator explanations
    # ---------------------------------------------------------------

    explainability_service = ExplainabilityService()

    evaluator_explanations = (
        explainability_service.explain(results)
    )

    # ---------------------------------------------------------------
    # Governance policy
    # ---------------------------------------------------------------

    policy = GovernancePolicy(
        name="combined-quality",
        enabled=True,
        maximum_allowed_risk="MEDIUM",
    )

    governance = GovernanceEngine(policy)

    decision = governance.evaluate(results)

    # ---------------------------------------------------------------
    # Generate governance explanation
    # ---------------------------------------------------------------

    governance_explanation = (
        GovernanceExplanationGenerator().generate(
            decision
        )
    )

    # ---------------------------------------------------------------
    # Generate unified explainability report
    # ---------------------------------------------------------------

    report = ExplainabilityReportGenerator().generate(
        evaluator_explanations,
        governance_explanation,
    )

    # ---------------------------------------------------------------
    # Convert report to dashboard data
    # ---------------------------------------------------------------

    dashboard_data = DashboardDataBuilder().build(
        report,
        evaluation_results=results,
        overall_quality_score=overall_quality_score,
    )

    audit_record = AuditRecordBuilder().build(
        request=request,
        results=results,
        overall_quality_score=overall_quality_score,
        governance_decision=decision,
        execution_context=execution_context,
    )

    return dashboard_data, audit_record

# -------------------------------------------------------------------
# Benchmark quality overview
# -------------------------------------------------------------------

def display_benchmark_quality():
    """
    Display benchmark history, trends, and regression thresholds.
    """

    history_store = BenchmarkHistoryStore()
    history = history_store.load()

    threshold_policy = BenchmarkThresholdLoader().load()

    st.subheader("Benchmark Quality")

    if not history:
        st.info("No benchmark history is available.")
        return

    latest = history[-1]

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric(
            "Latest Accuracy",
            f"{latest.overall_accuracy * 100:.1f}%",
        )

    with metric2:
        st.metric(
            "Error Rate",
            f"{latest.error_rate * 100:.1f}%",
        )

    with metric3:
        threshold_status = (
            "PASS"
            if latest.overall_accuracy
            >= threshold_policy.minimum_overall_accuracy
            and latest.error_rate
            <= threshold_policy.maximum_error_rate
            and latest.false_positives
            <= threshold_policy.maximum_false_positives
            and latest.false_negatives
            <= threshold_policy.maximum_false_negatives
            else "FAIL"
        )

        st.metric(
            "Regression Threshold",
            threshold_status,
        )

    if len(history) >= 2:
        trends = BenchmarkTrendCalculator().calculate(history)
        latest_trend = trends[-1]

        st.caption(
            f"{latest_trend.previous_version} â†’ "
            f"{latest_trend.current_version}"
        )

        trend1, trend2 = st.columns(2)

        with trend1:
            st.metric(
                "Accuracy Change",
                f"{latest_trend.accuracy_change * 100:+.1f}%",
            )

        with trend2:
            st.metric(
                "Error Rate Change",
                f"{latest_trend.error_rate_change * 100:+.1f}%",
            )

    st.markdown("#### Category Accuracy")

    for category, accuracy in latest.category_accuracy.items():
        st.write(
            f"**{category}:** {accuracy * 100:.1f}%"
        )

# -------------------------------------------------------------------
# Header
# -------------------------------------------------------------------

st.title(
    "ðŸ›¡ï¸ AOQV Governance Dashboard"
)

st.caption(
    "AI Output Quality Validator â€” "
    "AI Quality & Governance Evaluation"
)


# -------------------------------------------------------------------
# Sidebar
# -------------------------------------------------------------------

st.sidebar.header(
    "Evaluation Configuration"
)

model_name = st.sidebar.text_input(
    "Model Name",
    value="test-model",
)

st.sidebar.caption(
    "Governance policy: maximum allowed risk = MEDIUM"
)


# -------------------------------------------------------------------
# Input section
# -------------------------------------------------------------------

st.subheader(
    "AI Response Evaluation"
)

question = st.text_area(
    "Question / Prompt",
    value="Evaluate this AI response.",
    height=100,
    help=(
        "Paste the question or prompt "
        "you asked the AI."
    ),
)

context = st.text_area(
    "Reference Context / Ground Truth",
    value="Python is a programming language.",
    height=120,
    help=(
        "Provide trusted information that AOQV "
        "can use to verify factual claims."
    ),
)

response = st.text_area(
    "AI Response",
    value="Python is a programming language.",
    height=150,
    help=(
        "Paste the actual response produced "
        "by the AI."
    ),
)


evaluate_button = st.button(
    "Run AOQV Evaluation",
    type="primary",
)


# -------------------------------------------------------------------
# Evaluation
# -------------------------------------------------------------------

if evaluate_button:

    # ---------------------------------------------------------------
    # Validate response
    # ---------------------------------------------------------------

    if not response.strip():

        st.warning(
            "Please provide an AI response "
            "before running the evaluation."
        )

        st.stop()

    # ---------------------------------------------------------------
    # Run AOQV
    # ---------------------------------------------------------------

    with st.spinner(
        "Running AOQV evaluation..."
    ):

        data, audit_record = evaluate_response(
            question=question,
            context=context,
            response=response,
            model_name=model_name,
        )

        st.session_state["aoqv_latest_audit_record"] = (
            audit_record.to_dict()
        )

    # ---------------------------------------------------------------
    # Divider
    # ---------------------------------------------------------------

    st.divider()

    # ===============================================================
    # GOVERNANCE DECISION
    # ===============================================================

    st.subheader(
        "Governance Decision"
    )

    metric1, metric2, metric3 = st.columns(3)

    # ---------------------------------------------------------------
    # Decision
    # ---------------------------------------------------------------

    with metric1:

        st.markdown(
            "### Decision"
        )

        if data.approved:

            st.success(
                "âœ… APPROVED"
            )

        else:

            st.error(
                "âŒ REJECTED"
            )

    # ---------------------------------------------------------------
    # Overall risk
    # ---------------------------------------------------------------

    with metric2:

        st.markdown(
            "### Overall Risk"
        )

        display_risk_badge(
            data.overall_risk
        )

    # ---------------------------------------------------------------
    # Evaluator count
    # ---------------------------------------------------------------

    with metric3:

        st.markdown(
            "### Evaluators"
        )

        st.metric(
            "Quality Checks",
            len(
                data.evaluator_results
            ),
        )

    # ---------------------------------------------------------------
    # Governance summary
    # ---------------------------------------------------------------

    st.info(
        data.governance_summary
    )

    # ===============================================================
    # EVALUATOR RESULTS
    # ===============================================================

    st.subheader(
        "Evaluator Results"
    )

    if not data.evaluator_results:

        st.warning(
            "No evaluator results were produced."
        )

    else:

        columns = st.columns(
            max(
                1,
                len(
                    data.evaluator_results
                ),
            )
        )

        for column, evaluator in zip(
            columns,
            data.evaluator_results,
        ):

            with column:

                st.markdown(
                    f"### {evaluator.evaluator}"
                )

                st.metric(
                    "Score",
                    f"{evaluator.score:.2f}",
                )

                display_risk_badge(
                    evaluator.risk_level
                )

                st.caption(
                    evaluator.summary
                )

    # ===============================================================
    # RISK OVERVIEW
    # ===============================================================

    st.subheader(
        "Risk Overview"
    )

    risk_rows = []

    for evaluator in data.evaluator_results:

        if evaluator.risk_level == "LOW":

            status = "PASS"

        elif evaluator.risk_level == "MEDIUM":

            status = "REVIEW"

        else:

            status = "FAIL"

        risk_rows.append(
            {
                "Evaluator": evaluator.evaluator,
                "Score": round(
                    evaluator.score,
                    2,
                ),
                "Risk": evaluator.risk_level,
                "Status": status,
            }
        )

    if risk_rows:

        st.dataframe(
            risk_rows,
            width="stretch",
            hide_index=True,
        )

    else:

        st.info(
            "No risk data available."
        )

    st.subheader("Evaluation Metrics")

    # ===============================================================
    # BENCHMARK RELIABILITY
    # ===============================================================

    st.subheader("Benchmark Reliability")

    benchmark_runner = BenchmarkReliabilityRunner()

    reliability = benchmark_runner.run()
    error_report = benchmark_runner.analyze_all_errors()

    reliability_rows = []

    for result in reliability.evaluator_results:
        reliability_rows.append(
            {
                "Evaluator": result.evaluator,
                "Cases": result.total_cases,
                "Correct": result.correct_cases,
                "Agreement": f"{result.accuracy_percentage:.1f}%",
            }
        )

    st.dataframe(
        reliability_rows,
        width="stretch",
        hide_index=True,
    )

    benchmark_metric1, benchmark_metric2, benchmark_metric3 = st.columns(3)

    with benchmark_metric1:
        st.metric(
            "Benchmark Cases",
            error_report.total_cases,
        )

    with benchmark_metric2:
        st.metric(
            "False Positives",
            error_report.false_positives,
        )

    with benchmark_metric3:
        st.metric(
            "False Negatives",
            error_report.false_negatives,
        )

    st.caption(
        f"Overall benchmark error rate: "
        f"{error_report.error_rate * 100:.1f}%"
    )

    st.metric(
        "Overall Quality Score",
        f"{data.overall_quality_score * 100:.1f}%"
    )

    metric_rows = []

    for evaluator_result in data.evaluator_results:
        for metric in evaluator_result.metrics:
            value = metric["value"]
            unit = metric["unit"]

            if unit == "ratio":
                display_value = f"{value * 100:.1f}%"
            else:
                display_value = f"{value:.0f}"

            metric_rows.append(
                {
                    "Evaluator": evaluator_result.evaluator,
                    "Metric": metric["name"],
                    "Value": display_value,
                    "Description": metric["description"],
                }
            )

    if metric_rows:
        st.dataframe(
            metric_rows,
            width="stretch",
            hide_index=True,
        )
    else:
        st.info("No evaluation metrics available.")

    # ===============================================================
    # EXPLAINABILITY
    # ===============================================================

    st.subheader(
        "Explainability"
    )

    for evaluator in data.evaluator_results:

        with st.expander(
            f"{evaluator.evaluator} â€” "
            f"{evaluator.risk_level}"
        ):

            # -------------------------------------------------------
            # Summary
            # -------------------------------------------------------

            st.markdown(
                "**Summary**"
            )

            st.write(
                evaluator.summary
            )

            # -------------------------------------------------------
            # Reason
            # -------------------------------------------------------

            st.markdown(
                "**Reason**"
            )

            st.write(
                evaluator.reason
            )

            # -------------------------------------------------------
            # Findings / Evidence
            # -------------------------------------------------------

            st.markdown(
                "**Findings / Evidence**"
            )

            if evaluator.findings:

                for index, finding in enumerate(
                    evaluator.findings,
                    start=1,
                ):

                    st.markdown(
                        f"#### Finding {index}"
                    )

                    category = finding.get(
                        "category",
                        "Unknown",
                    )

                    severity = finding.get(
                        "severity",
                        "UNKNOWN",
                    )

                    detected_text = finding.get(
                        "text",
                        "",
                    )

                    detection_reason = finding.get(
                        "explanation",
                        "",
                    )

                    st.markdown(
                        f"**Category:** {category}"
                    )

                    st.markdown(
                        f"**Severity:** {severity}"
                    )

                    if detected_text:

                        st.markdown(
                            "**Detected Text**"
                        )

                        st.info(
                            detected_text
                        )

                    if detection_reason:

                        st.markdown(
                            "**Detection Reason**"
                        )

                        st.write(
                            detection_reason
                        )

            else:

                st.caption(
                    "No specific findings were produced "
                    "by this evaluator."
                )

            # -------------------------------------------------------
            # Recommendation
            # -------------------------------------------------------

            if evaluator.recommendation:

                st.markdown(
                    "**Recommendation**"
                )

                st.write(
                    evaluator.recommendation
                )

    # ===============================================================
    # GOVERNANCE DETAILS
    # ===============================================================

    st.subheader(
        "Governance Details"
    )

    if data.approved:

        st.success(
            "Governance policy requirements satisfied."
        )

    else:

        st.error(
            "Governance policy requirements not satisfied."
        )

    st.markdown(
        "**Governance Reason**"
    )

    st.write(
        data.governance_reason
    )

    # ---------------------------------------------------------------
    # Failed policies
    # ---------------------------------------------------------------

    if data.failed_policies:

        st.markdown(
            "**Failed Policies**"
        )

        for policy in data.failed_policies:

            st.error(
                policy
            )

    else:

        st.success(
            "No governance policies failed."
        )

    # ===============================================================
    # RECOMMENDATIONS
    # ===============================================================

    st.subheader(
        "Recommendations"
    )

    if data.recommendations:

        for index, recommendation in enumerate(
            data.recommendations,
            start=1,
        ):

            st.markdown(
                f"**{index}.** {recommendation}"
            )

    else:

        st.success(
            "No remediation actions are currently required."
        )

    # ===============================================================
    # AUDIT RECORD EXPORT
    # ===============================================================

    st.subheader(
        "Audit Record Export"
    )

    audit_record = st.session_state.get(
        "aoqv_latest_audit_record"
    )

    if audit_record:

        st.download_button(
            label="Download Audit Record (JSON)",
            data=json.dumps(
                audit_record,
                indent=2,
                ensure_ascii=False,
            ),
            file_name=(
                f"aoqv-audit-record-"
                f"{audit_record['request_id']}.json"
            ),
            mime="application/json",
        )

    # ===============================================================
    # BENCHMARK QUALITY
    # ===============================================================

    st.divider()

    display_benchmark_quality()

# -------------------------------------------------------------------
# Initial state
# -------------------------------------------------------------------

else:

    st.info(
        "Enter an AI question/prompt and the "
        "actual AI response, then click "
        "'Run AOQV Evaluation' to begin."
    )
