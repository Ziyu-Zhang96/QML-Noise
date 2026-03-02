"""Configuration loader with minimal validation and YAML fallback parsing."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .schema import BackendConfig, DataConfig, ExperimentConfig, QuantumConfig, TrainingConfig

_SUPPORTED_DIFF_BY_BACKEND: dict[str, set[str]] = {
    "pennylane": {"parameter_shift", "adjoint", "backprop"},
    "qiskit": {"parameter_shift"},
}


def _parse_simple_yaml(raw_text: str) -> dict[str, Any]:
    """Parse a constrained YAML subset used by this scaffold's default config.

    Supported format:
    - top-level sections ending with ':'
    - nested scalar key/value pairs with two-space indentation
    """
    parsed: dict[str, Any] = {}
    current_section: str | None = None

    for line in raw_text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if not line.startswith("  ") and stripped.endswith(":"):
            current_section = stripped[:-1]
            parsed[current_section] = {}
            continue
        if current_section is None:
            raise ValueError("Invalid config format: key/value outside of section.")
        if not line.startswith("  ") or ":" not in stripped:
            raise ValueError(f"Invalid config line: {line}")

        key, value = stripped.split(":", maxsplit=1)
        value = value.strip()
        if value.lower() in {"true", "false"}:
            casted: Any = value.lower() == "true"
        else:
            try:
                casted = int(value)
            except ValueError:
                try:
                    casted = float(value)
                except ValueError:
                    casted = value
        parsed[current_section][key] = casted

    return parsed


def _load_yaml_payload(config_path: Path) -> dict[str, Any]:
    """Load YAML, preferring PyYAML if available, with a strict local fallback parser."""
    raw = config_path.read_text()
    try:
        import yaml  # type: ignore

        return yaml.safe_load(raw)
    except ModuleNotFoundError:
        return _parse_simple_yaml(raw)


def _validate_quantum_assumptions(backend: str, diff_method: str) -> None:
    supported = _SUPPORTED_DIFF_BY_BACKEND.get(backend)
    if supported is None:
        raise NotImplementedError(f"Quantum backend '{backend}' is not yet wired in this scaffold.")
    if diff_method not in supported:
        raise NotImplementedError(
            "Unsupported backend+diff combination in current scaffold: "
            f"backend='{backend}', diff_method='{diff_method}'."
        )


def load_experiment_config(config_path: Path) -> ExperimentConfig:
    """Load and validate an experiment config from YAML."""
    payload = _load_yaml_payload(config_path)

    data = DataConfig(
        root_dir=Path(payload["data"]["root_dir"]),
        dataset_name=payload["data"].get("dataset_name", "QM9_2000"),
        cache_dir=Path(payload["data"].get("cache_dir", "artifacts/cache")),
    )
    backend = BackendConfig(
        device=payload["backend"].get("device", "cpu"),
        num_workers=payload["backend"].get("num_workers", 0),
    )
    quantum = QuantumConfig(
        backend=payload["quantum"].get("backend", "pennylane"),
        diff_method=payload["quantum"].get("diff_method", "parameter_shift"),
        optimizer_mode=payload["quantum"].get("optimizer_mode", "torch"),
    )
    training = TrainingConfig(
        seed=payload["training"].get("seed", 42),
        batch_size=payload["training"].get("batch_size", 32),
        epochs=payload["training"].get("epochs", 5),
        learning_rate=payload["training"].get("learning_rate", 1e-3),
    )

    _validate_quantum_assumptions(quantum.backend, quantum.diff_method)
    return ExperimentConfig(data=data, backend=backend, quantum=quantum, training=training)
