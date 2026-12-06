# Changelog

All notable changes to AI Output Quality Validator (AOQV) are documented here.

## [0.13.0] - 2026-10-18

### Added
- Structured audit records for evaluation executions.
- Execution metadata, including request identifiers, start timestamps, model information, and evaluator counts.
- Audit record serialization for structured reporting and downstream use.
- Benchmark quality and regression governance improvements.

### Improved
- Integration of audit records with the evaluation dashboard.
- Traceability of evaluation execution results.
- Test coverage for audit record construction, metadata, and serialization.

### Validation
- Full automated test suite: 445 tests passed.
- Distribution artifacts built and verified for the release.

## [0.12.0] - 2026-10-08

### Added
- Benchmark history and trend tracking.
- Benchmark quality reporting.
- Configurable benchmark quality thresholds.
- Regression governance for benchmark evaluation results.

### Improved
- Benchmark reporting across hallucination, bias, and toxicity evaluators.
- Visibility into benchmark quality and regression outcomes.

### Validation
- Full automated test suite: 428 tests passed.
- Benchmark regression report: 130 cases evaluated with 100% agreement.

## Earlier releases

See the Git release tags for earlier development milestones.
