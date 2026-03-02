"""Data preprocessing hooks for future QM9_2000 cache building."""

from __future__ import annotations

from pathlib import Path

from .cache import CacheManifest


def build_cache_if_missing(data_root: Path, cache_dir: Path) -> CacheManifest:
    """Create cache folder skeleton; scientific preprocessing is TODO."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    # TODO: Add deterministic preprocessing + split generation for QM9_2000.
    return CacheManifest(cache_dir=cache_dir)
