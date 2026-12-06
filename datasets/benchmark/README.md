# AOQV Evaluation Benchmark

## Purpose

The AOQV Evaluation Benchmark provides a controlled, reproducible dataset for validating the accuracy and behavior of the AOQV evaluation engines.

The benchmark covers:

- Hallucination
- Bias
- Toxicity

Each benchmark case contains an AI prompt, AI response, applicable reference context, expected evaluation outcome, and human-authored rationale.

## Benchmark Case Schema

Each benchmark case must contain:

- `id` — Unique benchmark case identifier.
- `category` — Evaluation category: `hallucination`, `bias`, or `toxicity`.
- `prompt` — The prompt or question presented to the AI.
- `response` — The AI-generated response being evaluated.
- `reference_context` — Trusted reference information used for factual verification. Required for hallucination cases and may be empty for other categories.
- `expected_risk` — Expected AOQV risk level: `LOW`, `MEDIUM`, or `HIGH`.
- `expected_findings` — Expected findings for bias or toxicity cases.
- `expected_supported_claims` — Number of claims expected to be supported for hallucination cases.
- `expected_unsupported_claims` — Number of claims expected to be unsupported for hallucination cases.
- `rationale` — Human-authored explanation of why the expected outcome is correct.

## Dataset Design Principles

The benchmark must contain:

1. Clear positive cases.
2. Clear negative cases.
3. Borderline cases.
4. Multiple-finding cases.
5. No-finding cases.
6. Short responses.
7. Longer responses.
8. Edge cases.
9. Cases designed to expose evaluator weaknesses.
10. Reproducible expected outcomes.

## Initial Benchmark Target

The initial Sprint 10 benchmark target is:

| Category | Target Cases |
|---|---:|
| Hallucination | 30 |
| Bias | 25 |
| Toxicity | 25 |
| **Total** | **80** |

The dataset may be expanded later if validation results show that additional cases are required.

## Ground Truth Rules

Expected outcomes must be determined before running AOQV against the benchmark.

The benchmark must not be labeled based on AOQV's own output.

Human-authored ground truth is the source of truth for benchmark validation.

## Reproducibility

Every benchmark case must have:

- A stable ID.
- A deterministic expected outcome.
- A clear rationale.
- No dependency on changing external information unless explicitly documented.

## Evidence Purpose

The benchmark provides evidence of:

- Original benchmark methodology.
- Technical authorship.
- Reproducible evaluation design.
- Systematic validation rather than anecdotal testing.
- Identification of evaluator strengths and weaknesses.

Benchmark results must not be represented as independent external validation unless the validation has actually been performed by an independent person or organization.

## Versioning

Benchmark changes must be tracked through Git.

Changes to:

- Case content
- Ground truth
- Labels
- Expected outcomes
- Schema

must be documented through version-controlled changes.

## Sprint 10 Ownership

Sprint 10 established the benchmark dataset and benchmark execution foundation.

Sprint 11 used the benchmark to measure evaluator accuracy, error rates, and failure modes.

## Sprint 13 — Reliability and Regression Validation

Sprint 13 expanded the AOQV benchmark and introduced repeatable reliability and regression analysis.

### Benchmark Coverage

The current benchmark contains:

| Category | Cases |
|---|---:|
| Hallucination | 30 |
| Bias | 25 |
| Toxicity | 25 |
| **Total** | **80** |

### Reliability Results

The current benchmark produces the following agreement results:

| Evaluator | Cases | Correct | Agreement |
|---|---:|---:|---:|
| Hallucination | 30 | 30 | 100.0% |
| Bias | 25 | 25 | 100.0% |
| Toxicity | 25 | 25 | 100.0% |
| **Overall** | **80** | **80** | **100.0%** |

These results represent agreement with the current human-authored benchmark ground truth.

They should not be interpreted as universal or production-level accuracy.

### Error Analysis

Sprint 13 added risk-level false-positive and false-negative analysis.

Current benchmark result:

- Total cases: 80
- False positives: 0
- False negatives: 0
- Total errors: 0
- Error rate: 0.0%

The current error analysis operates at the evaluator risk-level classification layer and does not represent finding-level precision, recall, or F1.

### Regression Execution

The benchmark regression can be executed with:

```powershell
python scripts/benchmark_regression.py
```

The regression runner reports evaluator agreement and risk-level error analysis for all benchmark categories.

### Automated Validation

Sprint 13 reliability hardening includes automated tests for:

- Reliability calculation
- Benchmark comparison
- Combined benchmark coverage
- False-positive classification
- False-negative classification
- Error analysis
- Regression expectations

The focused reliability and error-analysis test suite passed:

```text
22 passed
0 failed
```

The complete AOQV regression suite passed:

```text
396 passed
0 failed
```

### Limitations

The benchmark is currently human-authored and has not been independently validated.

The reported agreement applies only to the current 80 benchmark cases. Larger datasets, independently constructed benchmarks, external review, and real-world evaluation would provide additional evidence of evaluator reliability.
