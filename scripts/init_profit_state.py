#!/usr/bin/env python3
"""Create starter docs/profit files in the current repository."""
from pathlib import Path

FILES = {
    "current-opportunity.md": "# Current Opportunity\n\n",
    "buyer-validation.md": "# Buyer Validation\n\n",
    "offer.md": "# Offer\n\n",
    "build-spec.md": "# Build Spec\n\n",
    "verification-report.md": "# Verification Report\n\n",
    "break-test-report.md": "# Break Test Report\n\n",
    "asset-package.md": "# Asset Package\n\n",
    "decision-log.md": "# Decision Log\n\n",
    "next-actions.md": "# Next Actions\n\n",
}

def main() -> int:
    out = Path.cwd() / "docs" / "profit"
    out.mkdir(parents=True, exist_ok=True)
    for name, content in FILES.items():
        path = out / name
        if not path.exists():
            path.write_text(content, encoding="utf-8")
    print(f"Initialized {out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
