# HC-001 — independent Codespaces replication, 2026-12-23

Evidence: HAL-404 supplied terminal transcript; not a separately observed live terminal. The terminal reported main up to date; remote head at recording was 5a8386fcf8d7f0f8b2b916e03e0b5092a5af07a5 (the transcript did not print its HEAD).

## Environment
Lean 4.34.1 commit 5045d0056413266e57c625dcd7c365b10e377c52; Lake 5.0.0. 16 GiB free on /workspaces after installation.

## Results
- Python unittest discover: 7 passed in 0.060 s.
- Source integrity: all 3 PDFs matched manifest; SHA-256 reported:
  - cm-abelian-varieties.pdf: b8bdfb9767cc20f2748c8efe396068e9e540b3e675aa9726b1b0a53bbe35640c
  - abelian-powers.pdf: c035db86eb70657344f5b43f1a1b9a39952b946a9dca4cde21cf047300dfdbde
  - WITHDRAWN-eightfolds.pdf: 7318472a98297321fc61ab89aff328b72c9c8371ab90515e97bec2adb7223787
- For m = 1..5, claimed count 0; corrected count -2,-4,-6,-8,-10.
- Lean lean/TraceSigns.lean: four theorems checked. claimedCancellation, correctedCount, correctedNonzero, noNegativeTraceCorrection all reported only [propext, Quot.sound]; no sorryAx or errors in the supplied transcript.
- Elapsed Lean process time 31.834 s (user 0.924 s).

GitHub Actions run [51507223534](https://github.com/HAL-404/Hodge-Conjecture/actions/runs/51507223534) at remote head also reported success.

## Interpretation
This reproduces the elementary signed-count arithmetic under the specified sign convention; it does not independently derive the geometric orientation, establish existence of an admissible repair, or prove a Hodge theorem. Next: independently reconstruct the local orientation calculation from the archived manuscript and Lekili–Sheridan critique, and track CM Comparator scope separately.
