# Public preview validation

Artifact: `docs/index.html`
SHA-256: `4df3f2f4461f720c7d96e889cd2a2a5093c01f1e4fb1bc1aac91d8bf4532717f`
Review date: 2026-12-13

- Node 22.16.0: `node --test scripts/verify.mjs` — 17 passed, 0 failed.
- Installed Chromium, offline DOM fixture: 29 checks passed, including the exact hash CSP, synthetic example, mixed environments, duplicate resolution, missing custom-product identity, result focus, accessible control names, widths 320/390/768/1024/1440, reset, absence of automatic egress/storage, and an observed CSP-blocked negative-control request.
- Source references checked against the named official NIST pages. Numerical scoring is a KSO-defined preliminary rubric, not an externally calibrated risk score.
- GitHub Pages origin, production response headers, full accessibility conformance and multi-channel parity remain unverified at this checkpoint. A meta CSP is not a substitute for response-header policies; no frame-ancestors header is asserted. No customer infrastructure or live cryptographic assurance was tested.

Public preview only. Repeat hosted-origin and accessibility validation before broad promotion.
