import json

import pytest

from aoqv.metrics.benchmark_history import BenchmarkHistoryEntry
from aoqv.metrics.benchmark_history_builder import BenchmarkHistoryBuilder
from aoqv.metrics.benchmark_history_store import BenchmarkHistoryStore
from aoqv.metrics.benchmark_trend import BenchmarkTrendCalculator


def make_entry(version, accuracy, error_rate):
    return BenchmarkHistoryEntry(
        version=version,
        total_cases=130,
        overall_accuracy=accuracy,
        false_positives=0,
        false_negatives=0,
        error_rate=error_rate,
        category_accuracy={
            "Hallucination": accuracy,
            "Bias": accuracy,
            "Toxicity": accuracy,
        },
    )


def test_history_store_round_trip(tmp_path):
    store = BenchmarkHistoryStore(tmp_path / "history.json")
    entry = make_entry("v0.11.0", 1.0, 0.0)

    store.append(entry)

    loaded = store.load()

    assert loaded == [entry]


def test_history_store_rejects_duplicate_version(tmp_path):
    store = BenchmarkHistoryStore(tmp_path / "history.json")
    entry = make_entry("v0.11.0", 1.0, 0.0)

    store.append(entry)

    with pytest.raises(ValueError, match="already contains version"):
        store.append(entry)


def test_history_file_is_valid_json(tmp_path):
    path = tmp_path / "history.json"
    store = BenchmarkHistoryStore(path)

    store.append(make_entry("v0.11.0", 1.0, 0.0))

    data = json.loads(path.read_text(encoding="utf-8"))

    assert len(data) == 1
    assert data[0]["version"] == "v0.11.0"


def test_trend_calculator_returns_no_trend_for_single_entry():
    calculator = BenchmarkTrendCalculator()

    trends = calculator.calculate(
        [make_entry("v0.11.0", 1.0, 0.0)]
    )

    assert trends == []


def test_trend_calculator_detects_change():
    calculator = BenchmarkTrendCalculator()

    history = [
        make_entry("v0.11.0", 1.0, 0.0),
        make_entry("v0.12.0", 0.95, 0.05),
    ]

    trends = calculator.calculate(history)

    assert len(trends) == 1
    assert trends[0].previous_version == "v0.11.0"
    assert trends[0].current_version == "v0.12.0"
    assert trends[0].accuracy_change == pytest.approx(-0.05)
    assert trends[0].error_rate_change == pytest.approx(0.05)



def test_history_builder_creates_entry():
    builder = BenchmarkHistoryBuilder()

    reliability = type(
        "Reliability",
        (),
        {"average_agreement_rate": 1.0},
    )()

    error_report = type(
        "ErrorReport",
        (),
        {
            "total_cases": 130,
            "false_positives": 0,
            "false_negatives": 0,
            "error_rate": 0.0,
        },
    )()

    entry = builder.build(
        version="v0.11.0",
        reliability=reliability,
        error_report=error_report,
        category_accuracy={
            "Hallucination": 1.0,
            "Bias": 1.0,
            "Toxicity": 1.0,
        },
    )

    assert entry.version == "v0.11.0"
    assert entry.total_cases == 130
    assert entry.overall_accuracy == 1.0
    assert entry.error_rate == 0.0
    assert entry.category_accuracy["Hallucination"] == 1.0

def test_history_builder_extracts_category_accuracy():
    builder = BenchmarkHistoryBuilder()

    reports = {
        "Hallucination": type("Report", (), {"accuracy": 1.0})(),
        "Bias": type("Report", (), {"accuracy": 0.96})(),
        "Toxicity": type("Report", (), {"accuracy": 0.92})(),
    }

    result = builder.extract_category_accuracy(reports)

    assert result == {
        "Hallucination": 1.0,
        "Bias": 0.96,
        "Toxicity": 0.92,
    }

def test_trend_calculator_detects_regression():
    calculator = BenchmarkTrendCalculator()

    history = [
        make_entry("v0.11.0", 1.0, 0.0),
        make_entry("v0.12.0", 0.90, 0.10),
    ]

    trend = calculator.calculate(history)[0]

    assert trend.accuracy_change < 0
    assert trend.error_rate_change > 0
