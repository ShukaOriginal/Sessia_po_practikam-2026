from __future__ import annotations

import sys
from pathlib import Path


def setup_vendor_path() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    candidate_paths = [
        base_dir / ".vendor",
        Path.home() / "codex_django_vendor",
    ]

    for candidate in candidate_paths:
        if candidate.exists():
            sys.path.insert(0, str(candidate))
