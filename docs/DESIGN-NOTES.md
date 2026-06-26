# Design notes

This plugin decomposes the money-stack loop into separate capabilities:

- `opportunity-triage`: whether the idea deserves time
- `buyer-validation`: whether anyone may buy
- `offer-shaper`: how to make the pain sellable
- `profitable-build-spec`: what to build and not build
- `verification-harness`: whether it works
- `break-test`: where it fails
- `context-reset`: how to reset without losing state
- `asset-packager`: how to turn labor into reusable capital
- `council-session`: one-pass orchestration across all perspectives

Narrow skills are preferred over one giant prompt because the work modes differ. Buyer validation, implementation, verification, and packaging require different epistemic standards.
