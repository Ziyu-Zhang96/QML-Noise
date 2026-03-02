"""Protocol definitions for pluggable quantum execution backends."""

from __future__ import annotations

from typing import Protocol

import torch


class QuantumBackend(Protocol):
    """Protocol for backend-specific quantum forward evaluation."""

    def run(self, features: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
        """Execute quantum circuit logic and return embeddings."""
        ...
