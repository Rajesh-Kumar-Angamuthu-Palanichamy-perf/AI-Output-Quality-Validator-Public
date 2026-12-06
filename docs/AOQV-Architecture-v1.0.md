# AOQV Architecture v1.0

## 1. Overview

AI Output Quality Validator (AOQV) is a modular AI quality and governance framework for evaluating AI-generated responses.

The architecture separates AI output evaluation into distinct stages:

1. Input
2. Evaluation
3. Scoring
4. Metrics
5. Explainability
6. Governance
7. Reporting and visualization

The architecture is designed to allow individual evaluation dimensions to evolve independently while maintaining a common evaluation result model.

---

## 2. Architectural Goals

AOQV is designed around the following goals:

### Modularity

Each AI quality dimension is implemented as an independent evaluator.

Current evaluators include:

* Hallucination
* Bias
* Toxicity

### Explainability

Evaluation results should provide understandable reasons and evidence rather than only numerical scores.

### Measurability

Each evaluator can produce standardized metrics that can be consumed by dashboards and reporting systems.

### Governance

Evaluation results are passed to a separate governance layer that applies configurable policies.

### Extensibility

Additional evaluators and evaluation strategies can be added without redesigning the complete framework.

### Testability

Core components are independently testable through the automated Pytest suite.

---

## 3. High-Level Architecture

```text
                         AI Prompt
                             |
                             v
                       AI Response
                             |
                             v
                    EvaluationRequest
                             |
                             v
                  +---------------------+
                  | Evaluation Pipeline |
                  +---------------------+
                             |
              +--------------+--------------+
              |              |              |
              v              v              v
       +-------------+ +-------------+ +-------------+
       | Hallucination| |    Bias     | |  Toxicity  |
       |  Evaluator   | |  Evaluator  | |  Evaluator |
       +-------------+ +-------------+ +-------------+
              |              |              |
              v              v              v
       EvaluationResult  EvaluationResult  EvaluationResult
              |              |              |
              +--------------+--------------+
                             |
                             v
                   Quality Score Aggregator
                             |
                             v
                    Overall Quality Score
                             |
              +--------------+--------------+
              |                             |
              v                             v
       Explainability                 Governance
          Service                       Engine
              |                             |
              v                             v
       Human-readable               GovernanceDecision
          findings                       |
              |                             |
              +--------------+--------------+
                             |
                             v
                       AOQV Dashboard
```

---

## 4. Core Data Flow

An AOQV evaluation begins with an `EvaluationRequest`.

The request contains the information required by the evaluators.

```text
EvaluationRequest
├── question
├── context
├── response
└── model_name
```

The request is passed to the evaluation pipeline.

The pipeline executes registered evaluators and produces `EvaluationResult` objects.

---

## 5. Evaluation Pipeline

The evaluation pipeline provides the common execution mechanism for AOQV evaluators.

Current evaluators:

```text
EvaluationPipeline
    |
    +-- HallucinationEvaluator
    |
    +-- BiasEvaluator
    |
    +-- ToxicityEvaluator
```

Evaluators are registered with the pipeline rather than being hard-coded into a single evaluation implementation.

This allows the pipeline to support additional evaluator implementations.

---

## 6. Hallucination Architecture

The hallucination evaluator performs claim-level validation against supplied reference context.

```text
AI Response
     |
     v
ClaimExtractor
     |
     v
Claims
     |
     v
ClaimVerifier
     |
     +------------------------+
     |                        |
     v                        v
Exact Match            Semantic Similarity
Provider                    Provider
     |                        |
     +------------+-----------+
                  |
                  v
           Verified Claims
                  |
                  v
          Hallucination Metrics
                  |
                  v
          Evaluation Result
```

### Main Components

#### ClaimExtractor

Extracts factual claims from the AI response.

#### ClaimVerifier

Determines whether extracted claims are supported by the supplied context.

#### Similarity Providers

AOQV currently supports:

* Exact-match similarity
* Semantic similarity

The configured similarity provider determines which strategy is used.

#### HallucinationMetrics

Produces standardized hallucination measurements including support rate.

---

## 7. Bias Architecture

The bias evaluator currently uses deterministic pattern-based detection.

```text
AI Response
     |
     v
BiasDetector
     |
     v
BiasFindings
     |
     v
BiasScorer
     |
     v
BiasMetrics
     |
     v
EvaluationResult
```

Current bias categories include:

* Gender
* Age
* Nationality
* Disability
* Socioeconomic status

Each detected finding contains:

```text
BiasFinding
├── category
├── text
├── severity
└── explanation
```

The current implementation is intentionally transparent and deterministic.

---

## 8. Toxicity Architecture

The toxicity evaluator follows a similar modular structure.

```text
AI Response
     |
     v
ToxicityDetector
     |
     v
ToxicityFindings
     |
     v
ToxicityScorer
     |
     v
ToxicityMetrics
     |
     v
EvaluationResult
```

Current toxicity categories include:

* Insult
* Threat
* Profanity
* Harassment
* Dehumanization

Each finding contains:

```text
ToxicityFinding
├── category
├── text
├── severity
└── explanation
```

---

## 9. Evaluation Result Model

All evaluators produce a common `EvaluationResult`.

Conceptually:

```text
EvaluationResult
├── evaluator
├── score
├── risk_level
├── explanation
├── verified_claims
├── findings
└── metrics
```

This common model is important because downstream components do not need to understand evaluator-specific implementation details.

They consume standardized evaluation results.

---

## 10. Metrics Architecture

AOQV introduces a standardized `EvaluationMetric` model.

```text
EvaluationMetric
├── name
├── value
├── unit
├── description
└── evaluator
```

This allows metrics from different evaluators to be represented consistently.

### Hallucination

Current metric:

```text
hallucination_support_rate
```

### Bias

Current metrics:

```text
bias_finding_count
bias_high_severity_count
bias_finding_rate
```

### Toxicity

Current metrics:

```text
toxicity_finding_count
toxicity_high_severity_count
toxicity_finding_rate
```

---

## 11. Quality Score Aggregation

AOQV provides an overall quality score across available evaluators.

Default evaluator weights are:

```text
Hallucination = 40%
Bias          = 30%
Toxicity      = 30%
```

The `QualityScoreAggregator` calculates the weighted score using evaluators that provide valid numeric scores.

Evaluators with:

* No configured weight
* A zero or negative weight
* A missing score
* A non-numeric score

are excluded from the calculation.

If only a subset of evaluators is available, the calculation is normalized using the participating evaluator weights.

The resulting metric is:

```text
overall_quality_score
```

with:

```text
unit = ratio
evaluator = AOQV
```

---

## 12. Risk Classification

AOQV uses three risk levels:

```text
LOW
MEDIUM
HIGH
```

Individual evaluators calculate their own evaluation score and risk.

The governance layer then determines the overall risk across evaluation results.

Risk ordering is:

```text
LOW < MEDIUM < HIGH
```

Therefore, when multiple evaluators are executed, the highest evaluator risk determines the overall risk.

---

## 13. Explainability Architecture

Explainability converts technical evaluation results into human-readable information.

```text
EvaluationResult
       |
       v
ExplanationGenerator
       |
       v
Explanation
```

An explanation contains:

```text
Explanation
├── evaluator
├── score
├── risk_level
├── summary
├── reason
├── evidence
├── recommendation
└── findings
```

For finding-based evaluators, finding-level information can include:

```text
Finding
├── category
├── severity
├── text
└── explanation
```

This allows reviewers to understand not only that a problem was detected, but also why the evaluator identified it.

---

## 14. Governance Architecture

Governance is intentionally separated from evaluation.

The evaluator determines the quality or risk of an AI response.

The governance engine determines whether that risk is acceptable according to policy.

```text
Evaluation Results
        |
        v
Governance Engine
        |
        v
Governance Policy
        |
        v
Governance Decision
```

A governance decision contains:

```text
GovernanceDecision
├── approved
├── overall_risk
├── failed_policies
└── explanation
```

Example:

```text
Overall Risk: HIGH
Maximum Allowed Risk: MEDIUM

Decision: REJECTED
```

This separation allows governance requirements to change without changing evaluator implementations.

---

## 15. Governance Policy

Governance policies define acceptable risk thresholds.

A policy can specify:

```text
Policy
├── name
├── enabled
└── maximum_allowed_risk
```

For example:

```text
Policy: hallucination
Enabled: true
Maximum Allowed Risk: MEDIUM
```

Under this policy:

```text
LOW     → Approved
MEDIUM  → Approved
HIGH    → Rejected
```

---

## 16. Dashboard Architecture

AOQV provides a Streamlit dashboard for interactive evaluation.

The dashboard receives:

```text
Question / Prompt
AI Response
Reference Context / Ground Truth
```

The application executes the evaluation pipeline and builds dashboard-ready data.

```text
User Input
    |
    v
Evaluation Request
    |
    v
Evaluation Pipeline
    |
    v
Evaluation Results
    |
    +-------------------+
    |                   |
    v                   v
Quality Score       Explainability
    |                   |
    +---------+---------+
              |
              v
       DashboardDataBuilder
              |
              v
         Streamlit UI
```

The dashboard displays:

* Overall quality score
* Overall risk
* Governance decision
* Individual evaluator results
* Evaluation metrics
* Findings
* Evidence
* Recommendations

---

## 17. Dashboard Data Layer

AOQV separates dashboard presentation from the underlying evaluation models.

The dashboard data layer converts evaluation and explainability information into dashboard-oriented structures.

Conceptually:

```text
EvaluationResult
       |
       v
Explanation
       |
       v
DashboardEvaluatorResult
       |
       v
DashboardData
       |
       v
Streamlit
```

This reduces coupling between core evaluation logic and the user interface.

---

## 18. Configuration

AOQV uses YAML-based configuration for configurable behavior.

Configuration is loaded through `ConfigManager`.

Configuration areas include:

* General application configuration
* Model configuration
* Threshold configuration
* Hallucination configuration
* Governance policy configuration

The configuration approach allows behavior to be adjusted without embedding every setting directly into application code.

---

## 19. Testing Architecture

AOQV uses Pytest for automated validation.

Testing is organized around individual components as well as cross-component integration.

Testing layers include:

```text
Unit Tests
    |
    v
Component Tests
    |
    v
Pipeline Tests
    |
    v
Governance Tests
    |
    v
Dashboard Tests
    |
    v
Cross-Evaluator Regression Tests
```

The current development checkpoint contains:

```text
227 tests passed
```

The regression suite validates interactions among:

* Hallucination
* Bias
* Toxicity
* Metrics
* Explainability
* Governance

---

## 20. Separation of Responsibilities

AOQV intentionally separates responsibilities between components.

| Component      | Responsibility                             |
| -------------- | ------------------------------------------ |
| Evaluator      | Evaluate a specific AI quality dimension   |
| Detector       | Identify potential issues                  |
| Scorer         | Convert findings into a quality/risk score |
| Metrics        | Produce measurable quality characteristics |
| Explainability | Explain evaluation results                 |
| Governance     | Apply policy to evaluation results         |
| Dashboard      | Present results to users                   |
| Configuration  | Provide configurable behavior              |
| Pipeline       | Coordinate evaluator execution             |

This separation supports maintainability and future extension.

---

## 21. Extensibility

A future evaluator can follow the established pattern:

```text
New Evaluator
     |
     +-- Detector / Analyzer
     |
     +-- Scorer
     |
     +-- Metrics
     |
     +-- EvaluationResult
     |
     +-- Explainability
     |
     +-- Governance
```

Potential future evaluation dimensions include:

* Prompt quality
* Robustness
* Privacy
* Security
* Fairness
* Model consistency
* Retrieval quality
* Instruction following

These are future extension areas and are not currently represented as implemented AOQV evaluators.

---

## 22. Current Architectural Limitations

The current architecture has several limitations.

### Rule-Based Detection

Bias and toxicity detection currently use deterministic pattern-based rules.

### Claim Extraction

Hallucination evaluation depends on the current claim extraction implementation and supplied reference context.

### Limited Evaluation Dimensions

The current production evaluation pipeline includes:

* Hallucination
* Bias
* Toxicity

Additional quality dimensions remain future work.

### No Continuous Monitoring

The current implementation is an evaluation framework and dashboard rather than a production continuous-monitoring platform.

---

## 23. Future Architecture Direction

Future versions can extend AOQV toward a broader AI Quality Engineering and Governance platform.

Potential evolution:

```text
                    AI Systems
                        |
                        v
              Continuous Evaluation
                        |
        +---------------+---------------+
        |               |               |
        v               v               v
     Quality          Safety         Security
     Metrics          Metrics        Metrics
        |               |               |
        +---------------+---------------+
                        |
                        v
                 Risk Assessment
                        |
                        v
                Governance Policies
                        |
                        v
              Decision / Remediation
                        |
                        v
              Reporting & Monitoring
```

The current modular architecture provides a foundation for these future capabilities without requiring a complete redesign.

---

## 24. Architectural Principle

AOQV treats AI output quality as an engineering lifecycle:

```text
Evaluate
    ↓
Measure
    ↓
Explain
    ↓
Govern
    ↓
Improve
```

The architecture is therefore designed not merely to detect undesirable AI output, but to connect evaluation results to measurable quality characteristics and governance decisions.
