# Assurance edition validation - 2026-12-13

Parent Pages source: `3e73296ebbc50ccc2611f395b15a8b8080fbaff0`. Candidate HTML SHA-256: `7f980ad6282b9e12d8733eed8b53a3a19098a60e1b5d856c1ab9aa305ce6c036`. Git blob: `af56a535717b756ddeccfe2e982627ed9d846790`.

## Observed checks

- `node --test scripts/verify.mjs scripts/verify-workspace.mjs`: 49 passed, zero failures or skips; all 17 original evaluator tests retained unchanged. Tested 2,000 seeded synthetic companies, 14 industry templates, 17 technology families and 7,524 task/resource combinations. Verified conservative scoring, prerequisite enforcement, saved-session migration, overlap handling, stale and contradictory records, support decisions, exception and checked no-change/retirement paths, and bounded score behavior.
- A fully self-reported 100/100 example with missing prerequisite records yields only 20/100 checklist-supported preparation. The independently verified state stays Unassessed. A complete synthetic example can attain full checklist-supported credit without establishing technical assurance.
- `python evidence/browser-check.py`: 40 checks passed, repeated with exit status 0. Tested randomized examples, live score synchronization, direct new-tab resource, explicit prerequisite completion, saved-session download and restoration, invalid file rejection, 320/390/768/1024/1440-pixel viewports, named controls, CSP negative control, zero uncaught page errors and zero automatic assessment network requests. Local HTTP navigation was blocked by the runner; the browser tests used an offline DOM fixture with the original images embedded and a fixture-only CSP hash. The published HTML uses same-origin image files. Desktop and mobile previews visually reviewed.
- Source map register reconciled against the 37 task-resource entries plus foundational sources. Publication status and scope recorded where known. The reference checks do not prove every section jump works in a live browser. Source currentness is a dated review, not automatic monitoring.

## Decision and limits

Preserved visual identity, original raw rubric, source history, session data and local privacy boundary. Added checklist-supported credit rather than treating reported milestones as evidence; distinguish migration, retirement, no-change, and exceptions. This deliberately changes some old displayed scores and reopens newly required tasks. Only a reported evidence category is collected, not the underlying technical evidence. Numerical weights and urgency labels remain KSO-defined planning heuristics. No universal deadlines or product-level protection are inferred. No customer systems were tested. No proprietary backend, customer data, secrets, AI service or live cryptographic operations were added.

Direct-source mapping is not exhaustive for all vendor versions. Enterprise aggregation, actual-origin response headers and accessibility conformance, currentness automation, and independent cryptographic verification remain outside this validation. The GitHub Pages deployment and actual origin are separate release gates. Roll back by reverting the scoped assurance commit if a release regression is found; do not force-push or discard session files.

## Plain-language copy review - 2026-12-13

Parent: `ec680ac3840024aa8f7dcd9d6016c8df328a4c5f`. Candidate HTML SHA-256: `191e7bcbe4596a0aafa6454f6c75171497d546b694943741c44e720d1c4aee01`; Git blob: `cbff2027e269d909e07fe400aaeda5ec9f5f6585`.

Only the results explanation, the repeated resource help heading/instructions, and the corresponding script CSP hash changed in the page. The original scoring, task guidance, links and target/rel attributes, saved-session format, privacy controls, visual theme and source register remain intact. Development metadata remains in repository documentation rather than the results card.

All 49 Node regression tests passed. The Chromium fixture passed 42 checks, including two new assertions for concise results copy and a single linked resource with no redundant paragraph. The actual rendered results and resource panels were visually inspected. Local HTTP navigation was blocked; browser checks used the established offline DOM fixture with the original image bytes. Live deployment remains deliberately pending operator review.

## Reference guidance correction — 2026-12-13

Supersedes the previous copy review's removal of the entire resource paragraph. Restores the two useful sentences explaining how to use the reference and consult IT before changes; omits only the unnecessary sentence about other links. The results explanation, direct reference destinations, link attributes and all other page content remain unchanged. Recomputed the script CSP hash and corrected the browser assertion. Candidate HTML SHA-256: `bea2aabe15c8c4ab534d3360413b0b7a20663cae741ad01eed8008544fba9a96`. All 49 Node regression tests and 42 offline Chromium fixture checks passed. Hosted deployment remains pending operator review.

## Exhaustive reference-panel regression — 2026-12-13

Reconciled the correction with current Pages base `e0f4b01f9d436bbaa6bfb99bfd071af4743b578c` (PR #1 was merged before the restored copy reached its branch). The exact corrected HTML is unchanged. Added a test that executes the existing shared task renderer using a minimal DOM adapter. All 7,661 rendered task combinations, spanning 37 guide types and 17 categories, passed: one contextual reference, identical original link destination and label, new-tab security attributes, both useful explanatory sentences, and no unrelated link-following instructions anywhere in rendered task text. Covers every catalog product, unclassified input, conditional scope overlap, and completed milestones. All 50 Node tests passed (zero failures/skips); the earlier 42 browser-fixture checks apply to the same HTML bytes. This is not an external resource availability audit or a live browser test of every combination. No scoring, source mappings, session schema, branding or live Pages changes were made. Deployment remains pending review.
