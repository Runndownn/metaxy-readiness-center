# Metaxy Readiness Center

A free educational, browser-local post-quantum readiness assessment from KSO Cybersecurity. This public preview helps people identify technology groups, understand the questions to ask, and plan their next steps. It is not a vulnerability scanner, a certification, a verified enterprise inventory or a live migration service.

## Use the tool

GitHub Pages target: https://runndownn.github.io/metaxy-readiness-center/

- Choose an industry and organization size, then combine the technology and deployment groups you use. Select Not sure whenever information is missing.
- Answer planning, confidentiality-lifetime, criticality and connectivity questions. Inspect the score, answer coverage, reported milestone, system-specific questions and prioritized action list. A fictional example is available; clear it before assessing your own organization.
- Everything is calculated in page memory. No account, infrastructure access, hosted AI, automatic upload, analytics code or persistent browser storage is used. GitHub hosts the page; ordinary hosting request metadata is distinct from assessment answers. Links to official guidance open external sites. Do not enter sensitive information or credentials.

## How results work

The KSO-defined preliminary rubric `0.1.1-public-preview` uses 40% organizational preparation and 60% equally weighted system-group planning progress. Unknown values receive zero conservative credit; missing identity or risk context limits credit. Duplicate groups withhold the score. Answer coverage is not measured inventory coverage. An optimistic possible planning score resolves missing information and unknown progress; it is not a confidence interval or risk forecast. Even a reported 100/100 does not verify protection. Technology selections never certify vendor capabilities. Verified readiness stays unassessed.

The page includes primary NIST source links reviewed on 2026-12-13: final IR 8547, the NCCoE migration project, the PQC standards program, FIPS 203/204/205, SP 800-227 and updated CSWP 39upd1. These inform the guidance, not the numerical weighting. Confirm current product/version-specific capabilities and your own applicable requirements before selecting a migration path.

## Validate and maintain

`docs/index.html` is the self-contained public release artifact (no runtime dependencies or package installation). It contains the public-safe catalog, deterministic evaluator and user interface, with exact SHA-256 hashes for its inline script and style in a restrictive meta Content Security Policy. `docs/.nojekyll` allows static hosting. This repository distributes the public preview; it is not the authority for private Metaxy cryptographic services or future production assessment contracts.

Run `node --test scripts/verify.mjs` using a maintained Node.js runtime. The tests check hash parity, strict input validation, independent score examples, conservative unknown handling, duplicates, all 14 categories, source allowlists and the non-verification boundary. Before publishing a changed artifact, review the current official sources and errata, reconcile the versioned public-safe rubric with its maintained owner, rehash the exact script/style, rerun the tests, test browser interactions and confirm the actual hosted origin. Conduct a scheduled internal source review at least monthly and on material standard or vendor changes; never silently claim support or certification from announcements. Record changes and review dates before release. No automatic content changes or deployment from unreviewed external content.

The current version is a public educational preview. It does not perform live infrastructure discovery, host AI, accept secrets, perform cryptographic operations or change production systems. No blanket quantum-readiness, compliance or security guarantee is made.

Copyright KSO Cybersecurity LLC. No open-source license is granted by this preview. See the applicable GitHub terms for repository access.
