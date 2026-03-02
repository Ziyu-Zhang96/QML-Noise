"""Minimal entry point for cluster-friendly config-driven execution."""

from __future__ import annotations

from pathlib import Path

from qml_noise.config.loader import load_experiment_config
from qml_noise.train.trainer import Trainer
from qml_noise.utils.logging_utils import configure_logging


def run(config_path: Path) -> None:
    """Load config and invoke trainer lifecycle."""
    configure_logging()
    config = load_experiment_config(config_path)
    Trainer(config=config).fit()


if __name__ == "__main__":
    run(Path("src/qml_noise/config/defaults.yaml"))
