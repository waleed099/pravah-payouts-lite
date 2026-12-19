"""Load the merchant sample dataset used by load tests."""
from __future__ import annotations

import csv
from pathlib import Path


def load_merchants(path: str | Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
