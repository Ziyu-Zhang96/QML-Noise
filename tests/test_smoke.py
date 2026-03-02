from pathlib import Path

from qml_noise.config.loader import load_experiment_config
from qml_noise.reporting.report import build_summary_report


def test_config_loads_defaults() -> None:
    config = load_experiment_config(Path("src/qml_noise/config/defaults.yaml"))
    assert config.data.dataset_name == "QM9_2000"
    assert config.quantum.backend == "pennylane"


def test_report_empty_metrics() -> None:
    assert build_summary_report({}) == "No metrics recorded yet."
