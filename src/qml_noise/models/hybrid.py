"""Hybrid QGNN + quantum layer model skeleton."""

from __future__ import annotations

import torch
from torch import nn

from qml_noise.models.qgnn import QGNNEncoder
from qml_noise.quantum.layer import QuantumLayer


class HybridQMLQGNNModel(nn.Module):
    """Reference hybrid architecture with stable interface for phased expansion."""

    def __init__(self, qgnn_in_dim: int, hidden_dim: int, quantum_layer: QuantumLayer) -> None:
        super().__init__()
        self.encoder = QGNNEncoder(in_dim=qgnn_in_dim, hidden_dim=hidden_dim)
        self.quantum = quantum_layer
        self.readout = nn.Linear(hidden_dim, 1)

    def forward(self, node_features: torch.Tensor) -> torch.Tensor:
        latent = self.encoder(node_features)
        quantum_latent = self.quantum(latent)
        return self.readout(quantum_latent)
