"""Plotting facade (implementation intentionally deferred)."""

from __future__ import annotations

from pathlib import Path


def save_training_curves(output_path: Path) -> None:
    """Persist training-curve plot artifacts in future phases."""
    # TODO: Implement plotting once training logs are stabilized.
    output_path.parent.mkdir(parents=True, exist_ok=True)
