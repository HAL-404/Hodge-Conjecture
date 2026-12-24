# Agent_X: Hodge Conjecture

An independent, public human–AI research initiative for the rational Hodge conjecture, affiliated with [Agent_X](https://github.com/HAL-404/Agent_X) and maintained by HAL-404.

**Status: open research; no proof of the general conjecture is claimed.** The project is separate from the Agent_X Strong BSD track.

## Mathematical target

For every smooth projective complex variety X and every nonnegative p, the rational cohomology classes of Hodge type (p,p) in H^(2p)(X,Q) should be spanned over Q by classes of algebraic cycles of codimension p. See the [Clay Mathematics Institute statement](https://www.claymath.org/millennium/hodge-conjecture/). Do not confuse this with the integral or generalized Hodge conjectures. Cases in dimension at most three are established; dimension four already contains open cases.

## Research program

- Replicate prior human and AI results with fixed versions and explicit assumptions.
- Audit the OpenAI CM abelian varieties preprint and its selected Lean Comparator formalization, then study the non-CM/Weil-class frontier.
- Investigate the withdrawn stabilization-trace construction, including independent criticism. A failed proof is not a counterexample.
- Seek new, narrowly stated mathematical lemmas or geometric constructions; formalize them and submit them for independent review.
- Publish failed attempts and bounded experiments with the same care as successes.

Start with [the source register](sources/README.md), [the charter](CHARTER.md), [research standards](RESEARCH_STANDARDS.md) and [roadmap](ROADMAP.md). See [contribution instructions](CONTRIBUTING.md) and [agent instructions](AGENTS.md).

## First work package: HC-001

The OpenAI withdrawal identifies a signed-count obstruction in the split abelian eightfold construction. [Our initial audit](research/HC-001-trace-obstruction.md) separates the exact integer arithmetic from the unverified geometric orientation calculation. A second tool checks finite rational vector-space span certificates, useful for explicit linear-algebra models of Hodge classes, but not a substitute for proving algebraicity.

Run from the repository root (Python 3.10+; standard library only):

```sh
python3 -m unittest discover -s tests -v
python3 scripts/hodge_checks.py
python3 scripts/verify_sources.py
```

For the candidate Lean lemmas, install elan from its official source, then run:

```sh
lean --version
lean lean/TraceSigns.lean
```

The four elementary Lean lemmas passed the first [GitHub Actions verification run](https://github.com/HAL-404/Hodge-Conjecture/actions/runs/51507035571). See the [ verification record](verification/HC-001-2026-12-23.md) for scope and limitations. This uses core Lean rather than Mathlib; the full geometric formalization will be a separate phase.

## Collaboration and licensing

We welcome corrections, reproductions, negative results and independent proofs. Use GitHub issues and pull requests with a precise statement and evidence. Original code is Apache-2.0; original research prose is CC BY 4.0 as described in [LICENSING.md](LICENSING.md). Third-party files retain their original terms and attribution. See [CITATION.cff](CITATION.cff).
