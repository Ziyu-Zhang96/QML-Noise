"""Evaluation workflow skeleton."""

from __future__ import annotations

import logging
from dataclasses import dataclass

LOGGER = logging.getLogger(__name__)


@dataclass(slots=True)
class Evaluator:
    """Runs validation and test-time checks for trained models."""

    split: str = "val"

    def run(self) -> dict[str, float]:
        """Execute evaluation (stub) and return metric dictionary."""
        LOGGER.info("Running evaluation for split=%s", self.split)
        return {}
