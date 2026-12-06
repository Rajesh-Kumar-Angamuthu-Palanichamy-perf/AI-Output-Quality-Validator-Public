# Contributing to AOQV

Thank you for your interest in contributing to AI Output Quality Validator (AOQV).

AOQV is an AI quality and governance framework for evaluating AI-generated responses across dimensions such as hallucination, bias, and toxicity. Contributions that improve correctness, reliability, explainability, test coverage, and governance capabilities are welcome.

## Getting Started

### Prerequisites
- Python compatible with the project configuration
- Git
- pip

### Set Up the Development Environment

Clone the repository and navigate to the project directory:
```powershell
git clone https://github.com/Rajesh-Kumar-Angamuthu-Palanichamy-perf/AI-Output-Quality-Validator-Public.git

cd AI-Output-Quality-Validator-Public
```

Create and activate a virtual environment:
```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

Install the project dependencies:
```powershell
python -m pip install --upgrade pip

python -m pip install -e .

python -m pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl


```

## Run the Tests

Run the full automated test suite:
```powershell
python -m pip install pytest ruff

python -m pytest -v

python -m ruff check .
```

Before submitting a change, verify that relevant tests pass. Add or update tests when changing behavior or introducing functionality.

## Contribution Guidelines
- Keep changes focused and consistent with the existing project structure.
- Include tests for bug fixes and new functionality.
- Update documentation when behavior, configuration, or usage changes.
- Avoid committing credentials, access tokens, private data, or local environment files.
- Explain the purpose and impact of your change clearly in your pull request.

## Reporting Issues

When reporting an issue, include steps to reproduce it, the expected behavior, the observed behavior, and relevant error output. Remove secrets and sensitive information from logs before sharing them.

## Pull Requests

Describe the problem being addressed, summarize the implementation, and list the tests performed. Pull requests should be focused, reviewable, and supported by relevant test coverage.

Thank you for helping improve AOQV.

