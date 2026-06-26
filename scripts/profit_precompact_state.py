#!/usr/bin/env python3
"""Best-effort pre-compact state helper.

Reads hook JSON from stdin when provided and creates docs/profit/session-state.md
in the current working directory. This script is intentionally non-blocking:
it exits 0 even if it cannot read hook input.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
import json
import sys


def main() -> int:
    cwd = Path.cwd()
    out_dir = cwd / "docs" / "profit"
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = None
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else None
    except Exception:
        payload = None

    state = out_dir / "session-state.md"
    if not state.exists():
        state.write_text("# Session State\n\n", encoding="utf-8")
    with state.open("a", encoding="utf-8") as f:
        f.write(f"\n## Pre-compact snapshot: {datetime.now().isoformat(timespec='seconds')}\n\n")
        f.write("- Review current `docs/profit/*` files before resuming.\n")
        if payload:
            f.write("- Hook payload was received.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
