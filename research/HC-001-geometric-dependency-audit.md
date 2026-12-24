# HC-001 — geometric dependency audit (2026-12-23)

**Status: source-level audit, not a geometric proof or repair.**

## Pinpointing the failing step
Archived OpenAI TeX, revision adc7f1241b42e322a6451854ab7e4b4c146bf78a: [03-topology.tex, lines 235–242](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026/build/sections/03-topology.tex#L235-L242) defines the initial negative count from the self-intersection and Euler characteristic. [Lines 459–507](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026/build/sections/03-topology.tex#L459-L507) contain the local negative-double-point lemma and invoke Eliashberg–Murphy cancellation. [Lines 509–536](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026/build/sections/03-topology.tex#L509-L536) use the asserted cancellation to refill the puncture and preserve global data. The subsequent surgery (lines 538 onward) relies on that lemma.

The withdrawal corrects the sign of the reverse traces in that convention. The initial negative signed count cannot be zeroed by adding only negative traces. Thus cancellation and the downstream all-negative replacement have not been justified by this construction.

## Independent diagnosis
Lekili and Sheridan, [Rigidity, flexibility, and a sign error](https://arxiv.org/abs/2610.30976), §§3–4, identify a mismatch between the Whitney signed self-intersection convention and the convention in EEMS13: I(f) = -J(f). Their discussion identifies a surviving degree-two intersection in the stabilization procedure and a holomorphic-disc contribution that can obstruct the immersed Lagrangian in a particular regime. Consult [page 5](https://borowiecki.dev/pdf/2610.30976#page=5) and [page 6](https://borowiecki.dev/pdf/2610.30976#page=6) for the convention and local construction. The paper does not purport to refute every approach or analyze all subsequent proof steps.

The eightfold manuscript uses embedded surgery downstream; the critique discusses the broader obstruction strategy across the withdrawn family. Do not claim that the critique independently verifies every detail of this particular manuscript.

## Research gates
1. Compare local orientations in the EEMS13 source and archived proof; reproduce the convention change from definitions, not just the published correction.
2. A hypothetical alternative trace must contribute the required sign, preserve exactness and boundary data, and meet the actual cancellation theorem hypotheses.
3. If a degree-two generator survives, parity alone is insufficient. An alternative needs a justified vanishing or cancellation of the obstruction term, or a construction avoiding the generator entirely. Neither is established here.
4. Only then assess subsequent surgery, grading, homology, unobstructedness and mirror categorical comparison.

## Decision
Keep this branch as an obstruction audit, not an active claimed repair. Independently audit the CM abelian variety formalization and algebraic alternatives in HC-002/HC-004, rather than investing solely in the withdrawn method.

The Codespace lacked pdftotext, so the archived TeX was read through GitHub instead. No additional proof or Lean check is claimed by this note.
