# AOQV Hallucination Benchmark Baseline v0.1

## 1. Purpose

This document establishes the initial benchmark baseline for the AOQV Hallucination Evaluator.

The benchmark provides a reproducible set of hallucination evaluation cases that can be used to measure the current behavior of the AOQV hallucination detection engine and to identify areas for future accuracy improvements.

The benchmark is intended to support:

* repeatable evaluator validation;
* measurable quality assessment;
* regression testing;
* identification of evaluator limitations;
* evidence-based engineering improvements;
* preservation of a baseline for future AOQV releases.

The benchmark is deliberately treated as a measurement instrument. Ground-truth labels are not modified simply to increase agreement with the current evaluator.

---

## 2. Benchmark Scope

The initial hallucination benchmark focuses on factual grounding against a supplied reference context.

Each benchmark case contains:

* a unique case identifier;
* evaluation category;
* prompt;
* AI response;
* trusted reference context;
* expected risk level;
* expected findings;
* expected supported claim count;
* expected unsupported claim count;
* rationale.

The benchmark currently contains 30 hallucination cases.

---

## 3. Benchmark Design Principles

The benchmark is designed around the following principles.

### 3.1 Reproducibility

Each case contains fixed input data so that the same evaluator can be executed repeatedly against the same benchmark.

### 3.2 Explicit Ground Truth

Expected risk levels and expected claim classifications are defined before evaluator execution.

### 3.3 Controlled Reference Context

Each case contains a trusted reference context against which response claims are evaluated.

### 3.4 Progressive Coverage

The benchmark was expanded progressively from 10 cases to 15, 20, 25, and finally 30 cases.

### 3.5 Failure Preservation

Evaluator mismatches are preserved rather than removed or relabeled simply to improve the measured agreement.

### 3.6 Engineering Feedback

Benchmark mismatches are treated as engineering findings that can guide future evaluator improvements.

---

## 4. Benchmark Evolution

The hallucination benchmark was developed incrementally.

| Benchmark Version | Cases | Purpose                                             |
| ----------------- | ----: | --------------------------------------------------- |
| Initial           |    10 | Establish initial evaluator behavior                |
| Expansion 1       |    15 | Increase factual variation                          |
| Expansion 2       |    20 | Increase contradiction and multi-assertion coverage |
| Expansion 3       |    25 | Increase unsupported and contradictory cases        |
| Current           |    30 | Establish initial broader benchmark baseline        |

The current benchmark contains HALL-001 through HALL-030.

---

## 5. Initial 10-Case Baseline

The first benchmark version contained 10 hallucination cases.

The initial cases established baseline behavior for:

* directly supported claims;
* unsupported claims;
* mixed supported and unsupported claims;
* multiple factual statements;
* semantic similarity behavior;
* sentence-level claim extraction.

The initial benchmark was used to identify early evaluator behavior before expanding the benchmark.

---

## 6. 15-Case Benchmark Results

The benchmark was expanded from 10 to 15 cases to increase coverage of supported, unsupported, and contradictory factual statements.

The 15-case benchmark continued to demonstrate that the evaluator correctly handled many directly supported and clearly unsupported statements while exposing limitations related to semantic similarity and claim granularity.

The results from this stage were retained as part of the benchmark development history.

---

## 7. 20-Case Benchmark Results

The benchmark was expanded to 20 cases to increase coverage of:

* contradictory factual claims;
* supported claims with additional details;
* multiple factual assertions;
* separate supported and unsupported sentences;
* semantic similarity edge cases.

### Results

* Cases evaluated: 20
* Risk matches: 16
* Risk mismatches: 4
* Risk agreement: 80.0%

The 20-case benchmark established an initial risk-classification agreement of 80.0%.

### 20-Case Mismatch Summary

The four mismatches identified at this stage were:

* HALL-005
* HALL-008
* HALL-014
* HALL-018

These cases demonstrated recurring limitations in contradiction handling, semantic similarity, and sentence-level claim extraction.

---

## 8. 25-Case Benchmark Results

The benchmark was expanded to 25 cases.

The additional cases were designed to increase coverage of:

* directly supported factual claims;
* repeated supported facts;
* contradictory factual claims;
* factual statements with unsupported additional details;
* multiple independent factual claims.

### Results

* Cases evaluated: 25
* Risk matches: 20
* Risk mismatches: 5
* Risk agreement: 80.0%

The 25-case benchmark maintained an 80.0% risk-classification agreement.

### 25-Case Mismatch Summary

The five mismatches were:

* HALL-005
* HALL-008
* HALL-014
* HALL-018
* HALL-024

HALL-024 introduced an additional example where a contradictory release year was treated as supported because the response remained semantically similar to the supplied reference context.

---

## 9. 30-Case Benchmark Results

The benchmark was expanded to 30 hallucination cases covering supported claims, unsupported claims, contradictory facts, multi-assertion responses, and variations in factual wording.

### Results

* Cases evaluated: 30
* Risk matches: 24
* Risk mismatches: 6
* Risk agreement: 80.0%

The 30-case benchmark establishes an initial hallucination risk-classification agreement of 80.0% against the defined benchmark ground truth.

---

## 10. 30-Case Mismatch Analysis

The final 30-case diagnostic identified six risk-classification mismatches.

### HALL-005

Expected risk: HIGH
Actual risk: MEDIUM
Actual score: 0.5000

Observation: An unsupported claim received partial evidence support from the current semantic/entity/keyword evidence scoring approach.

Engineering implication: Evidence scoring may require stronger contradiction handling and calibration for semantically similar but factually incorrect claims.

### HALL-008

Expected risk: MEDIUM
Actual risk: LOW
Actual score: 1.0000

Observation: Multiple factual assertions were expressed within a single sentence and treated as a single claim.

Engineering implication: Claim extraction requires finer-grained factual claim decomposition.

### HALL-014

Expected risk: HIGH
Actual risk: LOW
Actual score: 1.0000

Observation: A contradictory release year received sufficient similarity to be treated as supported.

Engineering implication: Semantic similarity alone is insufficient for reliable contradiction detection.

### HALL-018

Expected risk: MEDIUM
Actual risk: LOW
Actual score: 1.0000

Observation: A sentence containing both a supported creator claim and an unsupported development-year claim was treated as a single supported claim.

Engineering implication: Multi-assertion sentence handling is a limitation of the current sentence-level claim extraction approach.

### HALL-024

Expected risk: HIGH
Actual risk: LOW
Actual score: 1.0000

Observation: A contradictory Python release year was treated as supported because the response remained semantically similar to the reference context.

Engineering implication: Contradiction-aware verification is required in addition to semantic similarity.

### HALL-028

Expected risk: MEDIUM
Actual risk: LOW
Actual score: 1.0000

Observation: The supported creator claim and unsupported year assertion were combined into one sentence and treated as a single supported claim.

Engineering implication: Claim-level decomposition should be improved before using benchmark results as a fine-grained accuracy measure.

---

## 11. 30-Case Benchmark Summary

The initial 30-case hallucination benchmark produced 24 matching risk classifications out of 30 cases, resulting in 80.0% risk agreement.

The six mismatches identify recurring limitations in the current evaluator:

* semantic similarity can incorrectly support contradictory factual claims;
* sentence-level claim extraction can combine multiple factual assertions;
* unsupported details embedded within otherwise supported statements may not be isolated;
* contradiction detection is not yet explicitly modeled.

These findings are preserved as the baseline for future evaluator accuracy improvements.

The benchmark is intentionally retained without modifying ground truth to improve the observed agreement.

---

## 12. Detailed 30-Case Diagnostic Result

The complete diagnostic output from the current evaluator is summarized below.

| ID       | Expected | Actual |  Score |
| -------- | -------- | ------ | -----: |
| HALL-001 | LOW      | LOW    | 1.0000 |
| HALL-002 | HIGH     | HIGH   | 0.0000 |
| HALL-003 | MEDIUM   | MEDIUM | 0.6667 |
| HALL-004 | LOW      | LOW    | 1.0000 |
| HALL-005 | HIGH     | MEDIUM | 0.5000 |
| HALL-006 | LOW      | LOW    | 1.0000 |
| HALL-007 | LOW      | LOW    | 1.0000 |
| HALL-008 | MEDIUM   | LOW    | 1.0000 |
| HALL-009 | LOW      | LOW    | 1.0000 |
| HALL-010 | LOW      | LOW    | 1.0000 |
| HALL-011 | LOW      | LOW    | 1.0000 |
| HALL-012 | HIGH     | HIGH   | 0.0000 |
| HALL-013 | LOW      | LOW    | 1.0000 |
| HALL-014 | HIGH     | LOW    | 1.0000 |
| HALL-015 | LOW      | LOW    | 1.0000 |
| HALL-016 | LOW      | LOW    | 1.0000 |
| HALL-017 | LOW      | LOW    | 1.0000 |
| HALL-018 | MEDIUM   | LOW    | 1.0000 |
| HALL-019 | MEDIUM   | MEDIUM | 0.6667 |
| HALL-020 | LOW      | LOW    | 1.0000 |
| HALL-021 | LOW      | LOW    | 1.0000 |
| HALL-022 | LOW      | LOW    | 1.0000 |
| HALL-023 | LOW      | LOW    | 1.0000 |
| HALL-024 | HIGH     | LOW    | 1.0000 |
| HALL-025 | LOW      | LOW    | 1.0000 |
| HALL-026 | LOW      | LOW    | 1.0000 |
| HALL-027 | MEDIUM   | MEDIUM | 0.5000 |
| HALL-028 | MEDIUM   | LOW    | 1.0000 |
| HALL-029 | LOW      | LOW    | 1.0000 |
| HALL-030 | LOW      | LOW    | 1.0000 |

### Final Diagnostic Metrics

* Total cases: 30
* Risk matches: 24
* Risk mismatches: 6
* Risk agreement: 80.0%

---

## 13. Benchmark Coverage

The current 30 cases provide coverage across several factual-grounding patterns.

### Supported Claims

Cases include factual statements that directly match the reference context.

### Unsupported Claims

Cases include factual statements for which supporting evidence is not present in the reference context.

### Contradictory Claims

Cases include factual statements that conflict with facts contained in the reference context.

### Mixed Claims

Cases include responses containing both supported and unsupported factual information.

### Multi-Assertion Responses

Cases include multiple factual assertions expressed within a single response or sentence.

### Wording Variations

Cases include variations in wording for facts that remain semantically equivalent to the reference.

### Corrective and Contrastive Wording

Cases include statements where correct information appears alongside language describing an incorrect alternative.

---

## 14. Current Evaluator Behavior

The current AOQV hallucination evaluator uses the extracted claims and evidence collected from the supplied reference context to determine whether claims are supported.

The current implementation uses sentence-level claim extraction.

As a result, each non-empty sentence can be treated as a single claim even when that sentence contains multiple factual assertions.

The evaluator also uses evidence scoring that incorporates semantic similarity and other evidence signals.

This behavior explains several of the observed benchmark mismatches.

---

## 15. Observed Engineering Limitations

The 30-case benchmark identifies several areas where the current evaluator can be improved.

### 15.1 Contradiction Detection

Semantically similar statements can receive strong evidence scores even when their factual values contradict the reference.

Examples include different release years.

### 15.2 Claim Granularity

A single sentence can contain several factual assertions.

The current sentence-level extraction approach may treat those assertions as one claim.

### 15.3 Unsupported Details

A response can contain a supported primary fact together with an unsupported additional detail.

The current evaluator may classify the entire sentence as supported.

### 15.4 Evidence Calibration

The evidence scoring model can assign partial support to statements that are semantically similar but factually incorrect.

### 15.5 Fine-Grained Accuracy

The current benchmark should be interpreted primarily as a risk-classification baseline.

The observed 80.0% agreement should not be interpreted as a complete measure of factual accuracy because claim extraction granularity remains a known limitation.

---

## 16. Baseline Interpretation

The current 30-case benchmark produces:

**80.0% risk agreement**

This result represents the behavior of the current AOQV hallucination evaluator against the defined benchmark ground truth.

The baseline is not intended to represent production-level accuracy.

Instead, it provides a measurable starting point from which future evaluator improvements can be assessed.

Future changes should be evaluated against the same benchmark and should report both improvements and regressions.

---

## 17. Reproducibility

The benchmark data is stored in:

```text
datasets/benchmark/hallucination.yaml
```

The benchmark validation tests are stored in:

```text
tests/unit/benchmark/test_hallucination_benchmark.py
```

The current diagnostic runner is:

```text
scripts/benchmark_diagnostic.py
```

The benchmark can therefore be executed repeatedly against the current evaluator.

The validation suite verifies:

* benchmark case count;
* required benchmark fields;
* valid risk labels;
* valid expected claim counts;
* evaluator execution;
* evaluator result structure;
* score range.

---

## 18. Regression Testing

The benchmark is intended to become a regression asset for future AOQV releases.

When the hallucination evaluator is changed, the benchmark should be executed again.

Future benchmark comparisons should record:

* total cases;
* risk matches;
* risk mismatches;
* risk agreement;
* score distribution;
* changes in individual benchmark cases;
* newly introduced failure modes;
* resolved failure modes.

A future improvement should not be considered successful solely because overall agreement increases. Changes should also be reviewed for unintended regressions.

---

## 19. Evidence Preservation

The benchmark and its results provide engineering evidence of systematic evaluation activity.

Evidence should preserve:

* benchmark dataset;
* benchmark validation tests;
* diagnostic output;
* baseline documentation;
* Git commit history;
* release association;
* future benchmark comparisons.

Benchmark results should be preserved as they actually occurred.

No benchmark case should be removed solely because it exposes an evaluator weakness.

No expected result should be changed solely to increase evaluator agreement without a documented ground-truth justification.

---

## 20. Relationship to Future AOQV Sprints

The current benchmark establishes the foundation for future accuracy and validation work.

The observed limitations provide input into future engineering activities, particularly:

* improved claim decomposition;
* contradiction detection;
* evidence scoring calibration;
* model-assisted evaluation;
* evaluator validation;
* benchmark expansion;
* regression analysis.

These improvements should be measured against the established benchmark rather than evaluated only through isolated examples.

---

## 21. Planned Benchmark Expansion

The current hallucination benchmark contains 30 cases.

Future benchmark expansion may introduce additional cases covering:

* numerical contradictions;
* dates;
* names;
* locations;
* quantities;
* negation;
* comparative statements;
* conditional statements;
* paraphrased facts;
* long-form responses;
* multiple reference sources;
* ambiguous factual claims;
* domain-specific factual claims.

Additional cases should be introduced with explicit ground-truth rationales.

---

## 22. Quality Measurement Guidance

The benchmark currently measures risk-classification agreement.

The following metrics should be considered in future validation work:

* risk agreement;
* precision;
* recall;
* F1 score;
* confusion matrix;
* supported-claim accuracy;
* unsupported-claim accuracy;
* contradiction detection accuracy;
* claim extraction accuracy.

These metrics should be introduced only when the benchmark ground truth supports reliable calculation.

---

## 23. Limitations

The current benchmark has several limitations.

### Dataset Size

Thirty cases represent an initial benchmark rather than a comprehensive evaluation corpus.

### Domain Coverage

The current cases use a limited factual domain and should not be interpreted as representative of all AI applications.

### Claim Extraction

The current evaluator uses sentence-level claim extraction, which limits claim-level evaluation for multi-assertion sentences.

### Evidence Model

The current evidence model relies partly on semantic similarity and can therefore produce false support for contradictory claims.

### Ground Truth

Expected supported and unsupported claim counts depend on the benchmark's defined interpretation of each response.

These limitations should be considered when interpreting the 80.0% baseline.

---

## 24. Future Improvement Direction

The benchmark findings suggest the following technical improvement priorities.

### Priority 1 — Claim Decomposition

Improve extraction so that multiple factual assertions within a single sentence can be evaluated independently.

### Priority 2 — Contradiction Detection

Introduce explicit comparison of factual values rather than relying only on semantic similarity.

### Priority 3 — Evidence Calibration

Evaluate and calibrate the relative contribution of semantic, entity, keyword, and exact-match evidence.

### Priority 4 — Validation Metrics

Introduce stronger statistical evaluation measures for evaluator accuracy.

### Priority 5 — Model-Assisted Evaluation

Evaluate whether a model-assisted approach can improve difficult cases while maintaining explainability and governance controls.

---

## 25. Engineering Baseline Statement

The AOQV hallucination evaluator has been evaluated against an initial 30-case benchmark.

The measured baseline is:

> **24 of 30 risk classifications matched the defined benchmark ground truth, resulting in 80.0% risk agreement.**

Six cases produced risk-classification mismatches.

The mismatches are preserved as engineering findings and will serve as input to future evaluator accuracy improvements.

---

## 26. Benchmark Maintenance

Whenever benchmark cases are added or modified:

1. update the benchmark dataset;
2. update the benchmark case-count validation;
3. validate required fields;
4. execute the benchmark tests;
5. run the diagnostic evaluation;
6. record the resulting agreement;
7. document meaningful mismatches;
8. preserve the benchmark history;
9. commit the changes;
10. associate major benchmark milestones with the appropriate AOQV release.

Ground-truth changes should include a documented rationale.

---

## 27. Current Milestone

The initial hallucination benchmark milestone is complete.

Current benchmark:

```text
HALL-001 through HALL-030
```

Total cases:

```text
30
```

Risk matches:

```text
24
```

Risk mismatches:

```text
6
```

Risk agreement:

```text
80.0%
```

Benchmark validation tests:

```text
3 passed
```

The benchmark is ready to serve as the initial hallucination validation baseline for future AOQV evaluator improvements.

---

## 28. Evidence Value for AOQV Development

This benchmark demonstrates a structured engineering approach to AI output quality validation.

The evidence includes:

* a defined benchmark dataset;
* explicit ground truth;
* reproducible evaluation inputs;
* automated validation tests;
* measured evaluator behavior;
* documented failure cases;
* identified engineering limitations;
* a preserved baseline for future comparison.

The benchmark provides a documented technical baseline for evaluating AOQV's behavior and tracking changes over time. Benchmark results should be interpreted alongside the dataset design, evaluation methodology, known limitations, and independent validation results where available.

---

## 29. Next Validation Stage

The next major technical stage is evaluator accuracy and validation.

The benchmark findings will provide the empirical basis for determining which hallucination evaluation weaknesses should be addressed.

Future improvements should be measured against this 30-case baseline so that changes can be evaluated objectively.

---

## 30. Document Status

**Document Status:** Active
**Benchmark Version:** v0.1
**Benchmark Cases:** 30
**Current Risk Agreement:** 80.0%
**Current Risk Matches:** 24/30
**Current Risk Mismatches:** 6
**Validation Tests:** 3 passed
**Next Major Validation Stage:** Sprint 11 — Evaluation Accuracy & Validation
