# HC-001 — Stabilization-trace obstruction

Status: exact arithmetic and limited certificate tests executed locally on 2026-12-23; Lean arithmetic check passed on GitHub Actions; geometric argument not reproduced.

## Problem
The withdrawn OpenAI eightfold manuscript starts with signed double-point count -m for positive integer m. It treats m reverse traces as contributing +m. The withdrawal notice instead assigns each trace sign -1 in its orientation convention. Thus the proposed operation changes the count to -2m, not zero. The invoked cancellation theorem requires vanishing signed count, so this argument does not establish the required embedded geometry.

## What we checked
- Python verifies both integer expressions for m=1 through 1000.
- Four elementary integer statements passed the first GitHub Actions Lean job. See the [verification record](../verification/HC-001-2026-12-23.md).
- The rational span tool generates exact coefficient or separating-functional certificates for finite explicit vectors; 400 deterministic random cases independently validate returned certificates, with additional boundary tests.
- Python 3.12.16: seven unit tests passed. No geometric claim is certified.

## Open mathematics
Derive the local orientations independently from the archived proof and Lekili–Sheridan's analysis. Identify any permitted operation yielding positive signed contributions while preserving exactness, orientation and all other geometric hypotheses. Merely changing an arithmetic sign is not a repair. If the original strategy cannot be repaired, record the obstruction and compare independent algebraic-geometric strategies. An abstract vector-span computation cannot establish the existence of algebraic cycles.

Sources: see sources/README.md. No novelty or general Hodge proof is claimed.
