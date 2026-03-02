"""Text-report builder for experiment summaries."""

from __future__ import annotations

from typing import Mapping


def build_summary_report(metrics: Mapping[str, float]) -> str:
    """Return a concise, deterministic metrics report string."""
    if not metrics:
        return "No metrics recorded yet."
    ordered = sorted(metrics.items())
    return "\n".join(f"{name}: {value:.6f}" for name, value in ordered)
