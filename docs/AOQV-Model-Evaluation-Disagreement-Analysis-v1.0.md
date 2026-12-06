# AOQV Model Evaluation Disagreement Analysis v1.0

## 1. Purpose

This document describes the disagreement-analysis capability introduced in Sprint 12.7 of the AI Output Quality Validator (AOQV).

The purpose of this capability is to compare deterministic AOQV evaluation results with model-assisted evaluation results and identify cases where the two evaluators assign different risk levels.

The design intentionally treats disagreement as an evaluation signal rather than automatically treating the model-assisted evaluator as the source of truth.

The model-assisted evaluator is therefore evaluated against:

1. The deterministic AOQV evaluator
2. The benchmark expectation
3. The model's reported confidence

This enables AOQV to identify evaluator disagreement and provide structured analysis for further investigation.

---

## 2. Evaluation Flow

The Sprint 12 model-assisted evaluation flow is:

```text
AI Response + Reference Context
              |
              v
   Deterministic AOQV Evaluation
              |
              v
   Model-Assisted Evaluation
              |
              v
      Benchmark Comparison
              |
              v
     Agreement / Disagreement
              |
              v
    Disagreement Analysis
              |
              v
       Governance Review
```

The disagreement-analysis layer does not replace the deterministic evaluator.

---

## 3. Disagreement Model

Each disagreement is represented by a `DisagreementAnalysis` object.

The analysis records:

* Benchmark case ID
* Expected benchmark risk
* Deterministic evaluator risk
* Model evaluator risk
* Model confidence
* Disagreement classification

The implementation is located in:

```text
src/aoqv/model_evaluation/disagreement.py
```

---

## 4. Disagreement Classification

AOQV classifies disagreements into the following categories:

### MODEL_HIGHER

The model assigns a higher risk level than the deterministic evaluator.

Example:

```text
Deterministic: LOW
Model: MEDIUM
```

or:

```text
Deterministic: MEDIUM
Model: HIGH
```

### MODEL_LOWER

The model assigns a lower risk level than the deterministic evaluator.

Example:

```text
Deterministic: HIGH
Model: MEDIUM
```

### MODEL_MATCHED_EXPECTATION

The model matches the benchmark expectation while the deterministic evaluator differs.

This identifies cases where the model-assisted evaluator agrees with the benchmark expectation and the deterministic evaluator does not.

### DETERMINISTIC_MATCHED_EXPECTATION

The deterministic evaluator matches the benchmark expectation while the model-assisted evaluator differs.

This is important because model disagreement does not automatically imply that deterministic AOQV evaluation is incorrect.

### BOTH_MISSED_EXPECTATION

Both evaluators differ from the benchmark expectation.

These cases require separate investigation because neither evaluator matched the benchmark expectation.

---

## 5. Disagreement Summary

Sprint 12.7 introduced `DisagreementSummary`.

The summary provides:

* Total disagreements
* Number of cases where the model assigned higher risk
* Number of cases where the model assigned lower risk
* Number of cases where deterministic evaluation matched the expectation
* Number of cases where model evaluation matched the expectation
* Average model confidence
* Deterministic evaluator match rate
* Model evaluator match rate

This allows disagreement results to be examined at both the individual-case and aggregate levels.

---

## 6. Disagreement Report

Sprint 12.7 introduced `DisagreementReport`.

The report contains:

```text
DisagreementReport
├── analyses
└── summary
```

The `analyses` collection contains individual disagreement records.

The `summary` provides aggregate measurements across those disagreements.

The report also exposes whether disagreements are present through the `has_disagreements` property.

The report is created through:

```text
DisagreementReportBuilder
```

This provides a single entry point for generating the disagreement report from benchmark comparisons.

---

## 7. Benchmark Validation

The disagreement-analysis implementation was validated using the existing hallucination benchmark.

The benchmark contains:

```text
30 hallucination cases
```

The deterministic evaluator produced the expected benchmark risk for all 30 cases following the Sprint 11 accuracy improvements.

The Sprint 12.7 integration test uses a case-aware mock model evaluator to simulate model-assisted results.

The test verifies that the complete benchmark can be converted into a disagreement report.

The validated test scenario produced:

```text
Total benchmark cases:       30
Disagreements:                 9
Agreements:                   21
```

The nine disagreements were:

```text
HALL-005
HALL-008
HALL-012
HALL-014
HALL-018
HALL-019
HALL-024
HALL-027
HALL-028
```

In this validation scenario, the deterministic evaluator matched the benchmark expectation for the disagreement cases while the mock model evaluator returned a lower risk level.

This demonstrates that the disagreement-analysis layer can distinguish evaluator disagreement from benchmark correctness.

---

## 8. Important Design Principle

A central design principle of Sprint 12 is:

> An LLM judge must not silently become the new source of truth.

The disagreement-analysis capability supports this principle by comparing model-assisted evaluation against deterministic evaluation and benchmark expectations.

A model-generated result is therefore treated as an additional evaluation signal rather than an automatic replacement for deterministic evaluation.

---

## 9. Confidence Handling

Model confidence is preserved as part of the disagreement analysis.

Confidence is not interpreted as proof of correctness.

A high-confidence model result can still disagree with the benchmark or deterministic evaluator.

Therefore:

```text
Model confidence
      ≠
Model correctness
```

Confidence is retained as supporting information for later investigation and calibration.

---

## 10. Testing

Sprint 12.7 introduced and expanded unit and integration tests for:

* Disagreement analysis
* Disagreement classification
* Disagreement explanations
* Disagreement summaries
* Disagreement report generation
* Benchmark disagreement analysis
* Case-aware mock model evaluation

The model-evaluation test suite completed with:

```text
84 passed
0 failed
```

The complete AOQV regression suite completed with:

```text
331 passed
0 failed
```

No regression failures were observed after the Sprint 12.7 implementation.

---

## 11. Technical Components

The Sprint 12.7 implementation includes:

```text
src/aoqv/model_evaluation/
├── disagreement.py
├── benchmark.py
├── judge.py
├── provider.py
├── parser.py
├── prompt.py
├── result.py
└── score.py
```

The disagreement-analysis functionality builds on the benchmark comparison and model-evaluation interfaces introduced earlier in Sprint 12.

---

## 12. Governance Relevance

Disagreement analysis provides a governance-oriented mechanism for evaluating the reliability of model-assisted quality assessment.

Instead of asking only:

> What did the model judge decide?

AOQV can additionally ask:

> Did the model-assisted evaluator agree with the deterministic evaluator?

and:

> Did either evaluator match the benchmark expectation?

This creates a structured foundation for future evaluation of:

* evaluator reliability
* model-judge calibration
* disagreement patterns
* confidence calibration
* benchmark performance
* governance safeguards

---

## 13. Evidence Significance

Sprint 12.7 provides evidence of engineering work in the area of AI quality evaluation and governance.

The implementation demonstrates:

* deterministic-versus-model evaluator comparison
* structured disagreement classification
* benchmark-based validation
* confidence tracking
* evaluator agreement measurement
* regression testing
* explicit safeguards against treating LLM judgments as authoritative

The implementation and test results should be considered technical evidence of the development process.

They do not, by themselves, establish external adoption, industry recognition, or major significance. Additional independent evidence would be required for those purposes.

---

## 14. Validation Record

Sprint:

```text
Sprint 12.7
```

Primary capability:

```text
Model-assisted evaluator disagreement analysis
```

Model-evaluation tests:

```text
84 passed
```

Full AOQV regression:

```text
331 passed
```

Benchmark size:

```text
30 hallucination cases
```

Validated disagreements:

```text
9
```

Repository state after validation:

```text
All tests passing
```

---

## 15. Next Development Stage

The next Sprint 12 activity should build on this foundation rather than replacing the deterministic evaluator.

Future work should focus on:

* model-assisted evaluation calibration
* evaluator agreement measurement
* benchmark comparison
* failure analysis
* safeguards
* regression testing
* documentation and release validation
