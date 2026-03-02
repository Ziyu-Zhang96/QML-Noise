"""Dataclass-based configuration schema for experiment orchestration."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Literal


@dataclass(slots=True)
class DataConfig:
    """Data-related paths and cache policies."""

    root_dir: Path
    dataset_name: str = "QM9_2000"
    cache_dir: Path = Path("artifacts/cache")


@dataclass(slots=True)
class BackendConfig:
    """Compute backend options for optional GPU execution."""

    device: Literal["cpu", "cuda"] = "cpu"
    num_workers: int = 0


@dataclass(slots=True)
class QuantumConfig:
    """Quantum layer backend and differentiation strategy selection."""

    backend: str = "pennylane"
    diff_method: str = "parameter_shift"
    optimizer_mode: str = "torch"


@dataclass(slots=True)
class TrainingConfig:
    """Training loop hyperparameters (skeleton phase)."""

    seed: int = 42
    batch_size: int = 32
    epochs: int = 5
    learning_rate: float = 1e-3


@dataclass(slots=True)
class ExperimentConfig:
    """Top-level experiment configuration object."""

    data: DataConfig
    backend: BackendConfig
    quantum: QuantumConfig
    training: TrainingConfig
