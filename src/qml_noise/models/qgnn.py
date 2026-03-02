"""QGNN encoder skeleton."""

from __future__ import annotations

import torch
from torch import nn


class QGNNEncoder(nn.Module):
    """Placeholder graph encoder to produce latent node/graph features."""

    def __init__(self, in_dim: int, hidden_dim: int) -> None:
        super().__init__()
        self.proj = nn.Linear(in_dim, hidden_dim)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.proj(x)
