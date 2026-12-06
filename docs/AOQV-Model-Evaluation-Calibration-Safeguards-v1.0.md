# AOQV Model Evaluation Calibration and Safeguards v1.0

## 1. Purpose

This document describes the calibration and safeguard mechanisms introduced for the AOQV model-assisted evaluation layer.

The objective is to ensure that an LLM-based evaluator remains an auxiliary evaluation mechanism and does not silently become the source of truth for AI output quality or governance decisions.

The calibration layer evaluates model confidence and agreement with the deterministic AOQV evaluator before allowing the model-assisted result to pass the calibration gate.

---

## 2. Design Principle

AOQV follows this principle:

> The LLM judge is an auxiliary evaluator, not the source of truth.

The deterministic AOQV evaluation remains the primary reference point.

Model-assisted evaluation is used to provide an additional evaluation signal that can be compared against the deterministic result.

---

## 3. Calibration Flow

The calibration flow is:

AI Response + Reference Context

→ Deterministic AOQV Evaluation

→ Model-Assisted Evaluation

→ Confidence Evaluation

→ Deterministic/Model Agreement Check

→ Calibration Decision

→ Accept or Require Review

The calibration layer does not independently make the final governance decision.

---

## 4. Calibration Policy

The calibration policy evaluates three primary conditions.

### 4.1 Minimum Confidence

The default minimum model confidence is:

0.80

A model-assisted evaluation below this threshold is not accepted and requires review.

### 4.2 Deterministic Agreement

By default, the model-assisted risk level must agree with the deterministic AOQV risk level.

For example:

Deterministic: HIGH
Model:         HIGH

passes the agreement requirement.

Where the model produces:

Deterministic: HIGH
Model:         MEDIUM

the evaluation is treated as a disagreement and requires review.

### 4.3 Review on Disagreement

Disagreement between the model-assisted evaluator and deterministic evaluator is treated as a review condition by default.

This prevents a high-confidence model result from silently overriding deterministic AOQV evaluation.

---

## 5. Configuration

Calibration settings are stored in:

```text
configs/model_evaluation.yaml
```

Current configuration:

```yaml
model_evaluation:
  calibration:
    minimum_confidence: 0.80
    require_deterministic_agreement: true
    require_review_on_disagreement: true
```

The configuration allows the calibration policy to be changed without modifying the evaluation logic.

---

## 6. Calibration Decision

The calibration layer produces a structured decision containing:

- accepted
- requires_review
- reason

Example accepted decision:

```text
accepted = true
requires_review = false
```

Example review decision:

```text
accepted = false
requires_review = true
```

The decision also includes an explicit reason so that the calibration outcome can be explained and audited.

---

## 7. Confidence Safeguard

Low-confidence model evaluations are not treated as reliable simply because the model produced a structured result.

For example:

```text
Model risk: LOW
Model confidence: 0.79
Deterministic risk: LOW
```

results in a review condition because the confidence is below the configured `0.80` threshold.

At exactly:

```text
0.80
```

the evaluation satisfies the configured minimum confidence requirement.

---

## 8. Disagreement Safeguard

The calibration layer explicitly checks the model result against the deterministic evaluator.

Example:

```text
Model risk: HIGH
Model confidence: 0.95
Deterministic risk: MEDIUM
```

The model has high confidence, but the evaluators disagree.

The calibration result therefore requires review rather than allowing the model result to override the deterministic evaluation.

---

## 9. Configurable Safeguards

The calibration policy supports configurable behavior for:

- minimum confidence
- deterministic agreement requirement
- review on disagreement

This enables different governance environments to establish different calibration policies while keeping the evaluation mechanism unchanged.

---

## 10. Boundary Conditions

The calibration implementation explicitly validates boundary behavior.

Tested cases include:

- confidence of `0.0`
- confidence just below `0.80`
- confidence exactly at `0.80`
- confidence of `1.0`
- invalid confidence above `1.0`
- invalid risk levels
- high-confidence agreement
- high-confidence disagreement

This prevents ambiguous behavior at policy boundaries.

---

## 11. Model Evaluation Result Integration

The calibration policy can operate directly on the structured:

```text
ModelEvaluationResult
```

object produced by the model-assisted evaluation layer.

The model result provides:

- risk level
- confidence
- score
- reasoning
- findings

The calibration layer uses the risk level and confidence as inputs to the calibration decision.

---

## 12. Package Integration

Calibration components are exposed through:

```text
aoqv.model_evaluation
```

The primary components are:

```text
CalibrationDecision
JudgeCalibrationPolicy
```

This keeps the calibration layer consistent with the existing model-evaluation package structure.

---

## 13. Testing

Focused calibration tests validate:

- calibration decision validation
- confidence threshold enforcement
- deterministic/model agreement
- configurable confidence thresholds
- configurable agreement requirements
- configurable review behavior
- threshold boundary conditions
- package-level imports
- integration with `ModelEvaluationResult`

Focused calibration test result:

```text
23 passed
```

The complete model-evaluation test suite was also executed:

```text
107 passed
```

The complete AOQV regression suite was executed:

```text
354 passed
```

No regression failures were observed.

---

## 14. Governance Relevance

The calibration layer introduces explicit controls around model-assisted evaluation.

Instead of treating an LLM judge as authoritative, AOQV establishes:

1. deterministic evaluation as the primary reference;
2. model confidence as a measurable signal;
3. evaluator agreement as a calibration condition;
4. disagreement as a review trigger;
5. configurable safeguards;
6. explicit calibration decisions and reasons.

This supports a governance-oriented evaluation architecture in which model-assisted systems remain subject to deterministic controls and review mechanisms.

---

## 15. Technical Components

The calibration implementation consists of:

```text
src/aoqv/model_evaluation/
├── calibration.py
├── result.py
├── judge.py
├── provider.py
├── parser.py
├── score.py
├── agreement.py
├── benchmark.py
└── disagreement.py
```

Configuration:

```text
configs/
└── model_evaluation.yaml
```

Tests:

```text
tests/unit/model_evaluation/
└── test_calibration.py
```

---

## 16. Evidence Significance

The calibration and safeguards implementation provides technical/project evidence of:

- model-assisted AI evaluation engineering;
- confidence-based safeguards;
- evaluator agreement controls;
- configurable governance policies;
- review triggers for model disagreement;
- validation through automated testing.

This artifact should be treated as project evidence rather than independent external recognition.

Confidence in the framework's effectiveness can be strengthened through independent validation, documented adoption, peer-reviewed publication, expert assessment, citations, and reproducible evaluation results where available.

---

## 17. Validation Record

Sprint:

```text
12.8 — Calibration and Safeguards
```

Validation results:

```text
Focused calibration tests: 23 passed
Model-evaluation regression: 107 passed
Full AOQV regression: 354 passed
```

Status:

```text
Functionally validated
```

---

## 18. Next Development Stage

The next stage is to complete the remaining Sprint 12 validation, documentation, evidence updates, and release preparation.

The model-assisted evaluation layer must continue to preserve the principle that model-generated judgments are supplementary signals rather than authoritative governance decisions.
