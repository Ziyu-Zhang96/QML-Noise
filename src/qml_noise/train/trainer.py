"""Training loop shell for phased implementation."""

from __future__ import annotations

import logging
from dataclasses import dataclass

from qml_noise.config.schema import ExperimentConfig

LOGGER = logging.getLogger(__name__)


@dataclass(slots=True)
class Trainer:
    """Coordinates model training with explicit lifecycle methods."""

    config: ExperimentConfig

    def fit(self) -> None:
        """Run the training process (stub)."""
        LOGGER.info("Starting training with config: %s", self.config)
        # TODO: Wire dataloaders, optimizer, and objective.
