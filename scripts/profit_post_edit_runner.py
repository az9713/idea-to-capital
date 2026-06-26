#!/usr/bin/env python3
"""Best-effort post-edit runner.

This script detects common test/lint commands but does not run them automatically.
It writes a reminder file so Claude can decide which verification command is safe.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path


def main() -> int:
    cwd = Path.cwd()
    out_dir = cwd / "docs" / "profit"
    out_dir.mkdir(parents=True, exist_ok=True)
    candidates = []
    if (cwd / "package.json").exists():
        candidates.extend(["npm test", "npm run lint"])
    if (cwd / "pytest.ini").exists() or (cwd / "pyproject.toml").exists() or (cwd / "tests").exists():
        candidates.append("pytest")
    if (cwd / "Makefile").exists():
        candidates.append("make test")

    msg = out_dir / "verification-reminders.md"
    with msg.open("a", encoding="utf-8") as f:
        f.write(f"\n## Edit detected: {datetime.now().isoformat(timespec='seconds')}\n\n")
        if candidates:
            f.write("Potential verification commands:\n")
            for c in candidates:
                f.write(f"- `{c}`\n")
        else:
            f.write("No standard test command detected. Ask Claude to inspect the repo and define one.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
