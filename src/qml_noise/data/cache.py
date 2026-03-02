"""Cache artifact metadata definitions."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class CacheManifest:
    """Tracks cache location and a simple schema version."""

    cache_dir: Path
    version: str = "v0"
