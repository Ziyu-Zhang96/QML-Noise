"""Dataset skeleton for QM9_2000 cached samples."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from torch.utils.data import Dataset


class QM9SubsetDataset(Dataset[dict[str, Any]]):
    """Placeholder dataset abstraction backed by precomputed cache artifacts."""

    def __init__(self, cache_dir: Path, split: str) -> None:
        self.cache_dir = cache_dir
        self.split = split
        self._items: list[dict[str, Any]] = []

    def __len__(self) -> int:
        return len(self._items)

    def __getitem__(self, index: int) -> dict[str, Any]:
        return self._items[index]
