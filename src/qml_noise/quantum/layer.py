"""Torch-compatible quantum layer wrapper."""

from __future__ import annotations

import torch
from torch import nn

from .backend import QuantumBackend


class QuantumLayer(nn.Module):
    """Lightweight adapter from torch tensors to configured quantum backend."""

    def __init__(self, backend: QuantumBackend, n_features: int) -> None:
        super().__init__()
        self.backend = backend
        self.weights = nn.Parameter(torch.zeros(n_features))

    def forward(self, features: torch.Tensor) -> torch.Tensor:
        return self.backend.run(features=features, weights=self.weights)
