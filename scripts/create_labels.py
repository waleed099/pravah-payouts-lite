"""Create (or update) every label in .shipyard/labels.yml on GitHub, using the GitHub CLI.

    gh auth login            # once
    python scripts/create_labels.py
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

LABELS = Path(__file__).resolve().parent.parent / ".shipyard" / "labels.yml"
ENTRY = re.compile(r'name:\s*"([^"]+)",\s*color:\s*"([0-9a-fA-F]{6})",\s*description:\s*"([^"]*)"')


def main() -> int:
    entries = [m.groups() for m in map(ENTRY.search, LABELS.read_text(encoding="utf-8").splitlines()) if m]
    if not entries:
        print("no labels found in", LABELS)
        return 1
    for name, color, desc in entries:
        cmd = ["gh", "label", "create", name, "--color", color, "--description", desc, "--force"]
        print("+", " ".join(cmd))
        subprocess.run(cmd, check=True)
    print(f"{len(entries)} labels created/updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
