# HC-002 — balanced sign connectivity submodel (2026-12-23)

## Preflight
HAL-404 Codespace transcript: four SHA-256 checks passed; 16 GiB workspace capacity available; elan, Lean, Lake present; comparator, landrun, lean4export missing, no systemd user service, previous Agent_X upstream clone absent. This is a preparation blocker, not a mathematical failure. Do not bypass isolation or compile the full library blindly. Comparator's documented independent checking assumptions include sandbox prerequisites; plan a separate suitable execution environment before running.

## Dependency path
Pinned OpenAI snapshot 25d68c071b4859f800ddbe07a3d51f37830104d2: GeometricAlgebraicity imports CMReduction.Core; Core invokes FourFactorSwitches with the witnesses in Established.lean. Established.connectivity delegates to PairSwitches.CM.connectivity_by_pair_switches. Established.switches delegates to fourFactorSwitchAlgebraicity_of_SurfaceConstruction using CycleCoefficientsP.p54_input, whose witness is SurfaceConstructionCycle.algebraic_cycle_realizing_switch. That geometric surface construction is a major dependency to inspect; the connectivity check alone cannot supply it.

[PairSwitches.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/HodgeConjecture/PairSwitches.lean) states a path theorem for odd sign patterns on the Galois group, including realization of intermediates. [Established.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/HodgeConjecture/CMReduction/Established.lean) and [CycleCoefficientsP.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/HodgeConjecture/CycleCoefficientsP.lean) identify the two distinct dependencies.

## Independent elementary model
Represent each odd sign type by one sign per conjugate pair; conjugation forces the omitted sign to be the negative. Balanced lists correspond to equal column sums. For a column, scan rows in order. If a row has the wrong sign, equal remaining sign counts guarantee a later row bearing the opposite mismatched sign. Exchange the two signs in that coordinate; no previous row or other coordinate changes. Continue. This gives an elementary constructive proof for finite rectangular sign matrices of equal balance. It is not an algebraic or geometric realization theorem.

Python code scripts/cm_switches.py constructs explicit transpositions; replay independently validates indices, actual exchanges, balance, and target. Empty and unbalanced cases included. Exhaustive rows=3, representative coordinates=3: 512 matrices, 64 balance classes, 8,000 ordered balanced pairs, maximum 3 transpositions. Four new tests executed locally, all passed. No novelty claim, Lean proof, full Comparator run, or algebraic-cycle certification.

Next: audit the actual surface-construction witness and the Galois/geometry bridge independently; formalize connectivity only with faithful statement and separate geometric hypotheses.
