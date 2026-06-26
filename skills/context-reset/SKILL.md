---
description: Preserve durable project state before clearing or compacting context so Claude Code can reset without losing business, technical, and verification state.
---

# Context Reset Skill

Use this before `/compact`, `/clear`, switching sessions, handing off to another agent, or pausing a project.

Input/context:

```text
$ARGUMENTS
```

## Mission

Write the minimum durable state needed to resume without the full conversation.

## Required files

Create or update:

```text
docs/profit/current-opportunity.md
docs/profit/buyer-validation.md
docs/profit/offer.md
docs/profit/build-spec.md
docs/profit/verification-report.md
docs/profit/break-test-report.md
docs/profit/asset-package.md
docs/profit/decision-log.md
docs/profit/next-actions.md
```

## Required summary

Write:

1. current project thesis
2. target buyer
3. offer
4. current build state
5. what is verified
6. what is not verified
7. blocking decisions
8. next 3 actions
9. files changed
10. commands needed to resume

## Rule

Do not save noisy transcript. Save executable state.
