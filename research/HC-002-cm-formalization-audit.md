# HC-002 — CM formalization dependency inspection, 2026-12-23

Status: upstream source inspected; full Comparator not independently run.

## Exact target
[Scope doc 032](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/032.md) identifies the October 6 CM preprint. The theorem quantifies over smooth integral projective complex group schemes, assumes the specified CM data on H¹, and asserts inclusion of rational Hodge classes in the codimension-p cycle-class span. The theorem is narrower than the general rational Hodge conjecture; the related Tate and standard conjecture claims are outside the selected statement.

## Challenge vs solution
- [Challenge.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/Challenge.lean) intentionally has a `sorry` as the challenge skeleton. This is not the submitted proof.
- [CM.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/CM.lean) defines CMH1Data using a rational vector-space model and diagonal field action preserving holomorphic filtration, not an assumed conclusion of algebraicity.
- [main.json](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/main.json) selects HodgeCM.hodge_conjecture_for_cm_abelian_varieties and permits propext, Quot.sound, Classical.choice; nanoda is disabled in this upstream config.
- [Solution.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/Solution.lean) calls [MainSubmission](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/HodgeConjecture/MainSubmission.lean), which imports [MainSolution](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/HodgeConjecture/MainSolution.lean).
- MainSolution obtains a geometric cycle via originalHodgeClass_nativeThomAlgebraic, transports it to the original cycle span via originalNativeCycle_mem_span and originalComponentClass_comparison, then rewrites using originalEvenBettiBridge.

## Audit priorities
1. [GeometricAlgebraicity](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/ComplexMultiplication/Reference/GeometricAlgebraicity.lean): inspect existence of a genuine geometric class; especially the imported CMReduction.Core.
2. [IntrinsicCycleSpan](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/ComplexMultiplication/Reference/IntrinsicCycleSpan.lean): algebraic-support and cycle membership transport.
3. [ComponentComparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/ComplexMultiplication/Reference/ComponentComparison.lean) and [EvenHodgeClasses](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/ComplexMultiplication/Reference/EvenHodgeClasses.lean): ensure native cycle/even Betti bridges actually identify the intended objects and nonzero normalizer. Inspect definitions and dependencies, not just names.
4. Run the Comparator on a pinned upstream clone with sufficient cache/disk after checking installations. The source inspection is not a kernel verification. Do not substitute the challenge skeleton or assume upstream claims verified from source text.

Upstream README recommends checking small portions; the full project may exceed Codespaces resources. Reuse an existing clone where possible. From the upstream lean directory the config is `ComparatorChallenges/HodgeConjectureCMAbelianVarieties/main.json`; see upstream Comparator README for installation of comparator, landrun, and lean4export, and dependency preparation.
