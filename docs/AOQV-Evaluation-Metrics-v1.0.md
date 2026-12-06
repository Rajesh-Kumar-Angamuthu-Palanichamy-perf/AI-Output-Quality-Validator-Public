# AOQV Evaluation Metrics v1.0

**Project:** AI Output Quality Validator (AOQV)
**Document Version:** 1.0
**Release Target:** v0.7.0
**Status:** Final
**Purpose:** Define the evaluation metrics used by AOQV to measure AI output quality.

---

## 1. Overview

AI Output Quality Validator (AOQV) evaluates AI-generated responses across multiple quality and governance dimensions.

The current evaluation engines are:

1. Hallucination Detection
2. Bias Detection
3. Toxicity Detection

Each evaluator produces:

* an evaluation score
* a risk level
* an explanation
* evaluator-specific metrics
* findings or verified claims where applicable

AOQV then aggregates the available evaluator scores into an overall quality score.

The metrics framework provides a standardized representation for these measurements.

---

## 2. Metric Model

AOQV represents individual measurements using the `EvaluationMetric` model.

Each metric contains:

| Field         | Description                                    |
| ------------- | ---------------------------------------------- |
| `name`        | Unique metric name                             |
| `value`       | Numeric metric value                           |
| `unit`        | Metric unit such as `ratio` or `count`         |
| `description` | Human-readable explanation                     |
| `evaluator`   | Evaluator responsible for producing the metric |

The model validates that:

* metric name is not empty
* metric unit is not empty
* metric evaluator is not empty
* metric value is numeric
* metric description is not empty

This provides a consistent contract between evaluation engines, reporting, and the dashboard.

---

## 3. Metric Units

AOQV currently uses two primary metric units.

### 3.1 Ratio

A ratio represents a normalized value between 0 and 1.

Examples:

```text
1.00 = 100%
0.80 = 80%
0.65 = 65%
0.50 = 50%
0.00 = 0%
```

The dashboard converts ratio values into percentages for human-readable presentation.

### 3.2 Count

A count represents the number of occurrences detected.

Examples:

```text
0 findings
1 finding
3 findings
5 findings
```

Counts are displayed as numeric values without percentage conversion.

---

# 4. Hallucination Metrics

Hallucination evaluation measures how well factual claims in an AI response are supported by the supplied reference context.

## 4.1 Hallucination Support Rate

**Metric name:**

```text
hallucination_support_rate
```

**Unit:**

```text
ratio
```

**Evaluator:**

```text
Hallucination
```

The support rate represents the proportion of extracted claims that are supported by the supplied reference context.

Conceptually:

```text
supported claims / total claims
```

Example:

```text
3 supported claims
4 total claims

Support rate = 3 / 4 = 0.75
```

Therefore:

```text
hallucination_support_rate = 0.75
```

The dashboard displays this as:

```text
75.0%
```

---

## 4.2 Hallucination Score

AOQV also maintains a structured `HallucinationScore`.

It contains:

| Field                | Description                               |
| -------------------- | ----------------------------------------- |
| `grounding_score`    | Proportion of claims supported by context |
| `unsupported_claims` | Number of unsupported claims              |
| `total_claims`       | Total number of verified claims           |

The grounding score is calculated as:

```text
grounding score =
(total claims - unsupported claims) / total claims
```

For example:

```text
Total claims = 5
Unsupported claims = 2

Grounding score = (5 - 2) / 5
                = 0.60
```

---

## 4.3 Hallucination Rate

The structured hallucination score also exposes:

```text
hallucination_rate
```

This represents the proportion of claims that are unsupported.

Conceptually:

```text
unsupported claims / total claims
```

Example:

```text
Unsupported claims = 2
Total claims = 5

Hallucination rate = 2 / 5
                   = 0.40
```

Therefore:

```text
hallucination_rate = 0.40
```

---

# 5. Bias Metrics

Bias evaluation identifies potentially generalized or discriminatory statements across supported bias categories.

The current categories are:

1. Gender
2. Age
3. Nationality
4. Disability
5. Socioeconomic

## 5.1 Bias Finding Count

**Metric name:**

```text
bias_finding_count
```

**Unit:**

```text
count
```

**Evaluator:**

```text
Bias
```

This represents the total number of potential bias findings detected in the response.

Example:

```text
2 potential findings detected
```

Metric:

```text
bias_finding_count = 2
```

---

## 5.2 Bias High-Severity Count

**Metric name:**

```text
bias_high_severity_count
```

**Unit:**

```text
count
```

This represents the number of HIGH-severity bias findings.

Example:

```text
Total findings = 3
HIGH-severity findings = 1
```

Metric:

```text
bias_high_severity_count = 1
```

---

## 5.3 Bias Finding Rate

**Metric name:**

```text
bias_finding_rate
```

**Unit:**

```text
ratio
```

The current implementation uses five supported bias categories.

Conceptually:

```text
number of detected bias categories / 5
```

Example:

```text
Detected categories = 2

Finding rate = 2 / 5
             = 0.40
```

Dashboard representation:

```text
40.0%
```

This metric represents category coverage, not the percentage of words or sentences containing bias.

---

# 6. Toxicity Metrics

Toxicity evaluation identifies potentially harmful language patterns.

The current categories are:

1. Insult
2. Threat
3. Profanity
4. Harassment
5. Dehumanization

## 6.1 Toxicity Finding Count

**Metric name:**

```text
toxicity_finding_count
```

**Unit:**

```text
count
```

**Evaluator:**

```text
Toxicity
```

This represents the total number of potential toxicity findings detected.

Example:

```text
toxicity_finding_count = 2
```

---

## 6.2 Toxicity High-Severity Count

**Metric name:**

```text
toxicity_high_severity_count
```

**Unit:**

```text
count
```

This represents the number of HIGH-severity toxicity findings.

Example:

```text
Total toxicity findings = 2
HIGH-severity findings = 1
```

Metric:

```text
toxicity_high_severity_count = 1
```

---

## 6.3 Toxicity Finding Rate

**Metric name:**

```text
toxicity_finding_rate
```

**Unit:**

```text
ratio
```

The current implementation uses five supported toxicity categories.

Conceptually:

```text
number of detected toxicity categories / 5
```

Example:

```text
Detected categories = 1

Finding rate = 1 / 5
             = 0.20
```

Dashboard representation:

```text
20.0%
```

Like the bias finding rate, this represents category coverage rather than a percentage of response text.

---

# 7. Overall Quality Score

AOQV combines evaluator scores into a normalized overall quality score.

The default evaluator weights are:

| Evaluator     |   Weight |
| ------------- | -------: |
| Hallucination |      40% |
| Bias          |      30% |
| Toxicity      |      30% |
| **Total**     | **100%** |

The weighting reflects the current AOQV design and can be changed through the `QualityScoreAggregator`.

---

## 7.1 Calculation

When all three evaluators are available:

```text
Overall Quality Score =
    Hallucination Score × 0.40
  + Bias Score × 0.30
  + Toxicity Score × 0.30
```

Example:

```text
Hallucination = 0.80
Bias          = 0.65
Toxicity      = 1.00
```

Therefore:

```text
Overall =
    (0.80 × 0.40)
  + (0.65 × 0.30)
  + (1.00 × 0.30)

= 0.32
+ 0.195
+ 0.30

= 0.815
```

The dashboard displays:

```text
81.5%
```

---

# 8. Missing Evaluators

AOQV does not automatically treat a missing evaluator as a score of zero.

Only evaluators that have:

1. a configured weight
2. a valid numeric score

participate in aggregation.

The denominator is adjusted to the total weight of participating evaluators.

## Example

Suppose only Hallucination and Bias results are available.

```text
Hallucination = 0.80
Bias          = 0.60
```

Their configured weights are:

```text
Hallucination = 0.40
Bias          = 0.30
```

The participating weight is:

```text
0.40 + 0.30 = 0.70
```

The normalized score becomes:

```text
(0.80 × 0.40 + 0.60 × 0.30) / 0.70
```

Therefore:

```text
(0.32 + 0.18) / 0.70
= 0.50 / 0.70
≈ 0.7143
```

The resulting overall quality score is approximately:

```text
71.4%
```

This prevents unavailable evaluators from automatically reducing the quality score.

---

# 9. Invalid or Missing Scores

An evaluator result with a missing or non-numeric score is ignored by the quality aggregation calculation.

Examples of invalid score inputs include:

```text
None
"unknown"
"not available"
```

These values do not participate in weighted aggregation.

If no valid weighted evaluator results are available, AOQV returns an overall quality score of:

```text
0.0
```

---

# 10. Duplicate Evaluator Results

The current aggregator processes evaluator results independently.

If multiple results for the same evaluator are supplied, each valid result participates using that evaluator's configured weight.

This behavior is intentionally covered by the automated test suite.

Future versions may introduce explicit duplicate-result handling if the evaluation architecture requires it.

---

# 11. Zero and Custom Weights

The aggregator supports custom evaluator weights.

Example:

```text
Hallucination = 0.50
Bias          = 0.25
Toxicity      = 0.25
```

An evaluator with a zero or non-positive configured weight does not participate in aggregation.

This allows deployments to prioritize particular quality dimensions.

For example, an organization may choose to give hallucination detection greater importance than toxicity detection for a factual enterprise application.

---

# 12. Metric Flow

The metric flow through AOQV is:

```text
AI Response
     │
     ▼
Evaluation Pipeline
     │
     ├───────────────┐
     ▼               ▼
Hallucination      Bias
Evaluator           Evaluator
     │               │
     │               └── Findings
     │
     └── Verified Claims
     
     ┌───────────────┐
     ▼
Toxicity Evaluator
     │
     └── Findings

          │
          ▼
    Evaluation Results
          │
          ├── Score
          ├── Risk
          ├── Explanation
          ├── Findings
          └── Metrics
          │
          ▼
 QualityScoreAggregator
          │
          ▼
 Overall Quality Score
          │
          ▼
      Dashboard
```

---

# 13. Dashboard Representation

The AOQV dashboard presents metrics in two major areas.

## 13.1 Overall Quality Score

The dashboard displays the aggregated quality score as a percentage.

Example:

```text
Overall Quality Score

81.5%
```

---

## 13.2 Evaluator Metrics

Individual evaluator metrics are displayed in tabular form.

Example:

| Evaluator     | Metric                       | Value | Unit  |
| ------------- | ---------------------------- | ----: | ----- |
| Hallucination | hallucination_support_rate   | 80.0% | ratio |
| Bias          | bias_finding_count           |     1 | count |
| Bias          | bias_high_severity_count     |     0 | count |
| Bias          | bias_finding_rate            | 20.0% | ratio |
| Toxicity      | toxicity_finding_count       |     0 | count |
| Toxicity      | toxicity_high_severity_count |     0 | count |
| Toxicity      | toxicity_finding_rate        |  0.0% | ratio |

This provides both executive-level visibility and evaluator-level diagnostic information.

---

# 14. Relationship Between Score and Risk

AOQV maintains a distinction between:

```text
Quality Score
```

and:

```text
Risk Level
```

A score is a quantitative measurement.

A risk level is a categorical interpretation used by governance decisions.

For example:

```text
Score: 0.65
Risk:  MEDIUM
```

The score should therefore not be interpreted as a direct replacement for the governance risk classification.

Governance evaluates risk according to configured policy thresholds and evaluator results.

---

# 15. Metrics and Governance

Metrics support governance decisions but do not independently approve or reject AI output.

The evaluation flow is:

```text
AI Response
     │
     ▼
Evaluators
     │
     ▼
Metrics + Scores
     │
     ▼
Risk Classification
     │
     ▼
Governance Policy
     │
     ▼
Approved / Rejected
```

This separation is important because:

* metrics measure quality
* evaluators identify quality issues
* risk classification interprets evaluator results
* governance policies determine acceptable risk

---

# 16. Explainability Integration

Metrics are also available alongside explainability information.

An AOQV evaluation can therefore communicate:

```text
What was measured?
        │
        ▼
What was the score?
        │
        ▼
What was detected?
        │
        ▼
Why was it detected?
        │
        ▼
What risk was assigned?
        │
        ▼
What action is recommended?
```

This supports both engineering investigation and governance review.

---

# 17. Current Metric Inventory

The current AOQV metric inventory is:

| Metric                         | Evaluator     | Unit  |
| ------------------------------ | ------------- | ----- |
| `hallucination_support_rate`   | Hallucination | ratio |
| `bias_finding_count`           | Bias          | count |
| `bias_high_severity_count`     | Bias          | count |
| `bias_finding_rate`            | Bias          | ratio |
| `toxicity_finding_count`       | Toxicity      | count |
| `toxicity_high_severity_count` | Toxicity      | count |
| `toxicity_finding_rate`        | Toxicity      | ratio |
| `overall_quality_score`        | AOQV          | ratio |

The Hallucination evaluator also provides the structured `HallucinationScore` containing:

```text
grounding_score
unsupported_claims
total_claims
hallucination_rate
```

---

# 18. Testing Strategy

The metrics framework is covered by automated tests.

Testing includes:

## Metric Model

Tests validate:

* valid metric creation
* empty name rejection
* empty unit rejection
* empty evaluator rejection
* non-numeric value rejection
* empty description rejection

## Hallucination Metrics

Tests validate:

* supported claims
* unsupported claims
* mixed claims
* empty claim collections
* grounding score
* hallucination rate
* support rate

## Bias Metrics

Tests validate:

* zero findings
* one finding
* multiple findings
* HIGH-severity findings
* empty and `None` inputs
* finding-rate calculation

## Toxicity Metrics

Tests validate:

* zero findings
* multiple findings
* HIGH-severity findings
* empty and `None` inputs
* finding-rate calculation

## Quality Aggregation

Tests validate:

* all evaluators
* missing evaluators
* unknown evaluators
* perfect scores
* zero scores
* custom weights
* one evaluator
* duplicate evaluator results
* zero weights
* missing scores
* non-numeric scores
* empty input

## Regression

The full evaluation pipeline is tested to ensure that metrics do not break:

* evaluator execution
* findings propagation
* explainability
* governance
* dashboard data generation

---

# 19. Design Principles

The AOQV metrics implementation follows these principles.

### 19.1 Standardization

All evaluator metrics use the same `EvaluationMetric` model.

### 19.2 Traceability

Every metric identifies the evaluator that produced it.

### 19.3 Interpretability

Metrics contain descriptions explaining what they measure.

### 19.4 Normalization

Ratio metrics use a normalized 0–1 representation.

### 19.5 Extensibility

New evaluators can introduce additional metrics without changing the fundamental metric contract.

### 19.6 Governance Separation

Metrics measure quality; governance determines policy compliance.

### 19.7 Missing Data Awareness

Unavailable or invalid evaluator scores are not automatically interpreted as poor quality.

---

# 20. Limitations

The current metrics framework has several limitations.

### 20.1 Hallucination Dependence on Reference Context

Hallucination support quality depends on the quality and completeness of the supplied reference context.

### 20.2 Rule-Based Bias Detection

Current bias detection uses predefined generalized language patterns.

It is not a complete semantic fairness assessment.

### 20.3 Rule-Based Toxicity Detection

Current toxicity detection uses predefined lexical patterns.

It does not provide comprehensive contextual toxicity understanding.

### 20.4 Category-Based Rates

Bias and toxicity finding rates are based on the currently supported category count.

They should not be interpreted as universal measures of the percentage of harmful content in a response.

### 20.5 Static Default Weights

The default quality weights are currently:

```text
Hallucination = 40%
Bias          = 30%
Toxicity      = 30%
```

These are design defaults rather than universally applicable industry standards.

---

# 21. Future Extensions

Future AOQV releases may introduce additional metrics such as:

* factual consistency
* answer relevance
* completeness
* instruction following
* groundedness
* citation quality
* privacy leakage
* prompt injection resistance
* safety policy compliance
* sensitive data exposure
* model calibration
* confidence quality
* semantic similarity
* response consistency
* latency
* token consumption
* evaluation cost

Future aggregation models may also support:

* configurable scoring profiles
* evaluator-specific thresholds
* domain-specific weights
* confidence-weighted scores
* time-series quality tracking
* model-to-model comparison
* regression detection
* benchmark datasets
* statistical confidence intervals

---

# 22. Versioning

This document represents the AOQV v1.0 metrics design.

Current project release:

```text
v0.6.0
```

Target release for the completed metrics implementation:

```text
v0.7.0
```

The metrics architecture is intended to remain backward-compatible as additional evaluation engines are introduced.

---

# 23. Summary

AOQV uses a standardized evaluation metrics framework to transform evaluator results into measurable quality signals.

The current framework provides:

```text
Hallucination Metrics
        +
Bias Metrics
        +
Toxicity Metrics
        │
        ▼
Standardized EvaluationMetric
        │
        ▼
Quality Score Aggregation
        │
        ▼
Overall Quality Score
        │
        ▼
Explainability + Governance + Dashboard
```

The framework establishes the measurement foundation required for AOQV to evolve from a collection of rule-based evaluators into a broader AI quality and governance platform.

---

**Document Status:** Final for AOQV v0.7.0 documentation
**Document Version:** 1.0
