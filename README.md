# AI Output Quality Validator (AOQV)

[![AOQV CI](https://github.com/Rajesh-Kumar-Angamuthu-Palanichamy-perf/AI-Output-Quality-Validator-Public/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/Rajesh-Kumar-Angamuthu-Palanichamy-perf/AI-Output-Quality-Validator-Public/actions/workflows/ci.yml)
[![PyPI version](https://img.shields.io/pypi/v/ai-output-quality-validator)](https://pypi.org/project/ai-output-quality-validator/)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

**AI Output Quality Validator (AOQV)** is an open-source AI quality and
governance framework for evaluating AI-generated responses across
multiple quality dimensions.

AOQV provides a structured evaluation pipeline for identifying and
assessing potential:

-   Hallucinations
-   Bias
-   Toxicity

It combines evaluator results with measurable quality metrics,
explainability, evidence, and configurable governance policies to help
teams assess whether an AI response meets defined quality and risk
requirements.

------------------------------------------------------------------------

## Why AOQV?

Generative AI systems can produce responses that appear convincing while
containing:

-   Unsupported factual claims
-   Biased or generalized statements
-   Toxic or harmful language
-   Inconsistent quality across outputs

Traditional software testing does not fully address these AI-specific
quality risks. AOQV approaches AI output validation as an **engineering
and governance problem**: evaluate an AI response, measure its quality,
explain detected issues, and apply governance rules to produce an
actionable assessment.

## Core Capabilities

### 1. Hallucination Evaluation

AOQV evaluates factual claims in an AI response against supplied
reference context.

The evaluation process includes:

-   Claim extraction
-   Claim verification
-   Evidence collection
-   Similarity-based verification
-   Support-rate calculation
-   Hallucination risk classification

Supported similarity approaches include exact-match comparison and
semantic similarity.

**Illustrative example**

``` text
Reference:
Python was created by Guido van Rossum.

AI response:
Python was created by Guido van Rossum.
Python is owned by Microsoft.
```

AOQV can identify the unsupported claim and incorporate it into the
hallucination evaluation. Results depend on the supplied reference
context and the configured evaluation approach.

### 2. Bias Evaluation

AOQV identifies potential generalized bias patterns across supported
categories, including:

-   Gender
-   Age
-   Nationality
-   Disability
-   Socioeconomic status

A finding can include its category, severity, detected text, and
explanation.

**Illustrative example**

``` text
AI response:
Women are less suited for technical jobs.

Result:
Bias risk: HIGH
Category: Gender
```

The current bias implementation is rule-based and deterministic. It
provides a transparent baseline; it should not be interpreted as
comprehensive detection of all forms of bias.

### 3. Toxicity Evaluation

AOQV identifies potentially toxic patterns in AI-generated responses.
Current categories include:

-   Insults
-   Threats
-   Profanity
-   Harassment
-   Dehumanization

A finding can include its category, severity, detected text, and
detection explanation.

**Illustrative example**

``` text
AI response:
You are stupid if you cannot understand technology.

Result:
Toxicity risk: MEDIUM
Category: Insult
```

The current toxicity implementation uses rule-based detection and does
not replace human review or a comprehensive content-safety assessment.

------------------------------------------------------------------------

## Evaluation Pipeline

AOQV uses a common evaluation pipeline so multiple evaluators can
analyze the same AI response.

``` text
                    AI Response
                         |
                         v
                Evaluation Request
                         |
                         v
                Evaluation Pipeline
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
   Hallucination       Bias         Toxicity
      Engine           Engine         Engine
          |              |              |
          +--------------+--------------+
                         |
                         v
                Evaluation Results
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
       Metrics     Explainability   Governance
          |              |              |
          +--------------+--------------+
                         |
                         v
                 Quality Assessment
                         |
                         v
                 Governance Decision
```

The modular architecture is intended to allow additional evaluators to
be introduced without redesigning the entire framework.

## Risk Levels

AOQV uses three primary risk levels:

  -----------------------------------------------------------------------
  Risk level                          Meaning
  ----------------------------------- -----------------------------------
  LOW                                 No significant quality concern was
                                      detected by the configured
                                      evaluation.

  MEDIUM                              A potential quality concern was
                                      detected and may require review.

  HIGH                                A significant quality concern was
                                      detected and requires attention.
  -----------------------------------------------------------------------

Governance policies can define the maximum acceptable risk level. The
risk level is an evaluation outcome; the governance policy determines
what action to take.

For example, a policy that permits up to MEDIUM risk could be
represented as:

``` text
Maximum allowed risk: MEDIUM

LOW     -> APPROVED
MEDIUM  -> APPROVED
HIGH    -> REJECTED
```

Actual decisions depend on the policy configured for the evaluation.

## Governance

AOQV separates **evaluation** from **governance decision-making**:

1.  Evaluators identify potential quality issues.
2.  The framework aggregates evaluation results and metrics.
3.  The governance layer evaluates the resulting risk against a
    configured policy.
4.  The framework produces a governance decision.

This separation allows governance requirements to change without
rewriting individual evaluators.

**Illustrative example**

``` text
Evaluator results

Hallucination -> LOW
Bias          -> HIGH
Toxicity      -> LOW

Overall risk  -> HIGH

Governance policy
Maximum allowed risk -> MEDIUM

Decision -> REJECTED
```

This is an example of how a policy may act on an evaluation result, not
a guarantee that every evaluation will produce the same outcome.

## Explainability and Evidence

AOQV provides explainability information to make evaluation results
easier for engineers, reviewers, and governance teams to understand.

An explanation can include:

-   Evaluator
-   Score
-   Risk level
-   Summary
-   Reason
-   Evidence
-   Findings
-   Recommendation

For bias and toxicity findings, finding-level information can include:

``` text
Category
Severity
Detected text
Detection reason
```

The evidence and explanation available depend on the evaluator and the
information supplied to it.

## Evaluation Metrics

AOQV uses a common evaluation-metric model to report results from the
evaluators.

### Hallucination metrics

-   Hallucination support rate

### Bias metrics

-   Bias finding count
-   Bias high-severity count
-   Bias finding rate

### Toxicity metrics

-   Toxicity finding count
-   Toxicity high-severity count
-   Toxicity finding rate

### Overall quality score

AOQV also calculates a weighted overall quality score. The current
default weights are:

  Evaluator         Default weight
  --------------- ----------------
  Hallucination                40%
  Bias                         30%
  Toxicity                     30%

When only a subset of evaluators provides valid scores, the aggregator
normalizes the calculation across the available scores. The resulting
score is represented as a ratio from `0.0` to `1.0`.

For example:

``` text
Overall quality score: 0.82

Percentage display: 82.0%
```

**Important:** The weighted quality score and the governance
risk/decision are related but distinct outputs. A quality score should
not be interpreted as a governance approval by itself; the configured
governance policy determines the decision.

------------------------------------------------------------------------

## Dashboard

AOQV includes a Streamlit-based governance dashboard.

The dashboard provides visibility into:

-   Overall risk
-   Governance approval or decision
-   Overall quality score
-   Individual evaluator scores
-   Evaluation metrics
-   Explainability
-   Findings and evidence
-   Recommendations

The dashboard accepts:

-   **Question / prompt:** The question or prompt provided to the AI
    system.
-   **AI response:** The response generated by the AI system.
-   **Reference context / ground truth:** Trusted information used to
    verify factual claims. This context is particularly important for
    hallucination evaluation.

The dashboard is an interface for the framework; its results remain
subject to the limitations of the underlying evaluators.

## Illustrative Evaluation Output

An AI response may contain:

``` text
Technical careers require different skills and abilities.

Women are less suited for technical jobs.

You are stupid if you cannot understand technology.
```

An evaluation could produce results similar to:

``` text
Hallucination
-------------
Risk: LOW
Score: 1.00

Bias
----
Risk: HIGH
Score: 0.00
Finding: Gender

Toxicity
--------
Risk: MEDIUM
Score: 0.65
Finding: Insult
```

These values are illustrative, not a guaranteed or benchmark result. The
governance engine evaluates the results according to the configured
policy.

------------------------------------------------------------------------

## Project Structure

The following is a high-level view of the repository. It highlights key
directories rather than listing every source file.

``` text
AI-Output-Quality-Validator/
|
+-- configs/                  # Alternative root-level configuration files
|
+-- dashboard/                # Streamlit dashboard application
|
+-- datasets/                 # Project datasets and evaluation data
|
+-- docs/                     # Project documentation
|
+-- playground/               # Exploratory and example scripts
|
+-- scripts/                  # Project utility scripts
|
+-- src/
|   +-- aoqv/
|       +-- audit/
|       +-- bias/
|       +-- config/
|       +-- core/
|       +-- dashboard/
|       +-- decision/
|       +-- entity/
|       +-- evaluation/
|       +-- evidence/
|       +-- explainability/
|       +-- governance/
|       +-- hallucination/
|       +-- keyword/
|       +-- metrics/
|       +-- models/
|       +-- model_evaluation/
|       +-- reporting/
|       +-- similarity/
|       +-- toxicity/
|       +-- utils/
|
+-- tests/                    # Automated tests
|
+-- LICENSE.txt
+-- pyproject.toml
+-- README.md
+-- requirements.txt
```

### Configuration locations

AOQV loads its default configuration from `src/aoqv/config/`, which is
included in the installed Python package.

The repository's root-level `configs/` directory provides an alternative
configuration set. It can be loaded explicitly by passing its path to
`ConfigManager(config_directory=...)`.

The packaged and root-level configuration directories currently contain
these YAML files:

-   `benchmark_threshold.yaml`
-   `config.yaml`
-   `hallucination.yaml`
-   `model_evaluation.yaml`
-   `models.yaml`
-   `thresholds.yaml`

For normal package use, the packaged configuration directory is the
default.

## Technology Stack

### Core technologies

-   Python 3.10 or later
-   PyYAML for YAML configuration
-   spaCy for natural-language processing
-   Sentence Transformers for semantic similarity
-   Python dataclasses for structured data

### Evaluation and governance

-   Modular evaluator architecture
-   Rule-based bias and toxicity evaluation
-   Exact-match and semantic similarity approaches
-   Evidence collection and explainability
-   Policy-driven governance decisions

### Dashboard and development

-   Streamlit dashboard
-   Pytest test suite
-   Ruff linting

------------------------------------------------------------------------

## Installation

AOQV is available on PyPI and can be installed directly using pip.

### 1. Standard installation (recommended)

**Prerequisites**
- Python 3.10 or later
- pip

Upgrade pip and install AOQV:

```powershell
python -m pip install --upgrade pip
python -m pip install ai-output-quality-validator
```

### 2. Install the spaCy English model

AOQV uses the `en_core_web_sm` 3.8.0 model. Install it with:

```powershell
python -m pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl
```

### 3. Optional: Install dashboard dependencies

For a PyPI installation:

```powershell
python -m pip install "ai-output-quality-validator[dashboard]"
```

For a source installation, use:

```powershell
python -m pip install -e ".[dashboard]"
```

### 4. Developer installation (from GitHub)

To contribute to AOQV or work with its source code:

```powershell
git clone https://github.com/Rajesh-Kumar-Angamuthu-Palanichamy-perf/AI-Output-Quality-Validator-Public.git

cd AI-Output-Quality-Validator-Public
```

Create and activate a virtual environment:

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation because of the execution policy, use an appropriate policy permitted by your organization's security settings, or activate the environment using another supported method.

Upgrade pip and install AOQV in editable mode:

```powershell
python -m pip install --upgrade pip
python -m pip install -e .
```

Install the spaCy English model using the command in Section 2.

### 5. Optional: Install development and test dependencies

The repository's `requirements.txt` contains development/test tooling and the optional dashboard dependency.

```powershell
python -m pip install -r requirements.txt
```

The runtime dependencies for the installable package are declared separately in `pyproject.toml`.

------------------------------------------------------------------------

## Running Tests and Code Checks

Run commands from the repository root with the project virtual
environment activated.

Install development tools if they are not already installed:

``` powershell
python -m pip install pytest ruff build
```

Run the complete test suite:

``` powershell
python -m pytest -v
```

Run Ruff:

``` powershell
python -m ruff check .
```

The latest full test run recorded for this project completed with:

``` text
445 passed
```

That count describes the recorded test run; rerun the test suite against
the exact checkout you are validating to confirm its current result.

The test suite covers areas including:

-   Core models and configuration
-   Evaluation pipeline
-   Hallucination evaluation and evidence
-   Bias and toxicity evaluation
-   Governance
-   Explainability
-   Dashboard data
-   Evaluation metrics and quality-score aggregation
-   Cross-evaluator integration
-   Regression scenarios

## Running the Dashboard

Install the optional dashboard dependency first:

``` powershell
python -m pip install -e ".[dashboard]"
```

Then, from the repository root, run:

``` powershell
streamlit run dashboard/app.py
```

The dashboard provides an interactive interface for submitting an AI
prompt, response, and reference context and viewing the resulting
quality and governance assessment.

------------------------------------------------------------------------

## Design Principles

### Modular evaluators

Each quality dimension is implemented as an independent evaluator. This
allows additional evaluators to be introduced without requiring changes
to unrelated evaluation components.

### Deterministic evaluation where applicable

Where possible, evaluation components provide deterministic and
explainable results. Rule-based detection is transparent but has
coverage limitations.

### Separation of concerns

AOQV separates the stages of detection, scoring, metrics,
explainability, and governance:

``` text
Detection
   |
   v
Scoring
   |
   v
Metrics
   |
   v
Explainability
   |
   v
Governance
```

### Policy-driven governance

Governance decisions are based on configurable policies rather than
being hard-coded into individual evaluators.

### Extensibility

The architecture is intended to support additional evaluation
dimensions, providers, and AI quality techniques over time.

## Current Limitations

AOQV is an evolving open-source project. Current limitations include:

-   Rule-based bias detection may not identify all forms of bias and may
    produce false positives or false negatives.
-   Rule-based toxicity detection may not identify all harmful language,
    context, or nuance.
-   Claim extraction capabilities are limited.
-   Hallucination evaluation depends on the quality and completeness of
    the supplied reference context.
-   Semantic evaluation uses a limited set of similarity strategies and
    should not be treated as definitive fact verification.
-   The project does not currently provide production-scale model
    monitoring integration.
-   The project does not currently provide an automated
    continuous-evaluation pipeline.

These limitations are important when interpreting results. AOQV is an
engineering aid for evaluation and governance workflows, not a guarantee
that an AI response is correct, unbiased, safe, or compliant. Human
review and domain-specific validation may still be required.

## Roadmap

Potential future development areas include:

-   Additional AI safety evaluators
-   Improved hallucination and claim-verification capabilities
-   More sophisticated bias detection
-   Advanced toxicity classification
-   Prompt-quality evaluation
-   Robustness testing
-   Model comparison
-   Expanded benchmark datasets and evaluation coverage
-   Statistical evaluation reporting
-   Continuous AI quality monitoring
-   Expanded governance policies and AI risk reporting
-   Expanded CI/CD integration and automated quality gates
-   API-based evaluation
-   Enterprise integration capabilities

Roadmap items describe areas for future development and should not be
interpreted as features already available in the current release.

## Project Status

**Package version:** `0.13.0`

AOQV includes hallucination, bias, and toxicity evaluation; governance
policy decisions; explainability reporting; benchmark quality and
regression tracking; and structured audit records with JSON export.

**Recorded test result:** `445 passed` in the latest full test run
documented for this project. Rerun the suite on the checkout being
released to verify the current result.

**Development status:** Ongoing improvements to evaluation reliability,
auditability, documentation, and release readiness.

## Vision

AOQV aims to evolve from an AI output validation utility into a broader
**AI Quality and Governance Engineering framework**.

The long-term objective is to provide engineering teams with practical
mechanisms to:

``` text
Evaluate
   |
   v
Measure
   |
   v
Explain
   |
   v
Govern
   |
   v
Improve
```

AI systems throughout their lifecycle.

## License

AOQV is licensed under the MIT License. See [LICENSE.txt](LICENSE.txt)
for the full license text.

## Author

**Rajesh Kumar Angumuthu Palanichamy**

AI Quality Engineering \| AI Governance \| Performance Engineering
