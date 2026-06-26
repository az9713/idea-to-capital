---
description: Verify whether a built feature, automation, app, or AI workflow actually works under realistic buyer-facing conditions.
---

# Verification Harness Skill

Use this after implementation or before claiming a project is complete.

Input/context:

```text
$ARGUMENTS
```

## Mission

Prove whether the artifact works. Do not equate "code exists" with "product works."

## Required procedure

1. Restate the claimed functionality.
2. Identify buyer-visible success criteria.
3. Inspect relevant files and README instructions.
4. Identify available test commands.
5. Run available tests when safe.
6. Launch or execute the app/workflow when feasible.
7. Check edge cases.
8. Check failure behavior.
9. Check logs, error messages, and hidden assumptions.
10. Produce a verification report.

## Verification report format

- **Claimed functionality**
- **Verified functionality**
- **Evidence observed**
- **Failed checks**
- **Unverified assumptions**
- **Required fixes**
- **Demo path**
- **Final verdict**: `WORKING`, `PARTIAL`, or `NOT WORKING`

## Durable output

If working in a repo, create or update:

```text
docs/profit/verification-report.md
```
