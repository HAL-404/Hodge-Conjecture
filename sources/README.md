# Source register — snapshot 2026-12-23

Links indicate research leads, not independently verified conclusions. OpenAI repository snapshot: [25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2). Its README labels these manuscripts as research outputs at varying verification stages. The root Apache-2.0 license was checked at source, including the archived revision.

## Mirrored, unmodified PDFs

| Source (author: OpenAI) | Local PDF | Status |
|---|---|---|
| [The rational Hodge conjecture for CM abelian varieties, Sep 30 2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026) | [PDF](openai/cm-abelian-varieties.pdf) | Restricted claim; upstream selected formalization exists, not independently rerun |
| [Weil classes and Hodge classes on abelian powers, Oct 6 2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Weil-classes-and-Hodge-classes-on-abelian-powers-October-6-2026) | [PDF](openai/abelian-powers.pdf) | Restricted claim; depends on CM theorem |
| [Algebraicity of Weil classes on split abelian eightfolds, Sep 18 2026](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026/paper.pdf) | [ARCHIVED WITHDRAWN PDF](openai/WITHDRAWN-eightfolds.pdf) | Withdrawn Oct 6 2026; never cite as established proof |

Source Git blob IDs verified equal to imported blobs. See [manifest](manifest.json) and run python3 scripts/verify_sources.py on a checked-out tree to verify source identity against pinned SHA-256 digests and Git blob IDs.

The [Oct 6 revised CM preprint](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026) is also mirrored as [revised PDF](openai/cm-abelian-varieties-revised.pdf). Its upstream version note identifies citation updates; the Sep 30 version remains archived. The revised edition is the paper named by Lean doc 032.

## GitHub and formalization
- [OpenAI math](https://github.com/openai/math) — main AI source archive.
- [CM Lean scope](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/032.md) — selected theorem, not universal conjecture.
- [OpenAI Comparator instructions](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/README.md).
- [Eightfold withdrawal notice](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026/README.md).
- [K3 products withdrawal](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-rational-Hodge-conjecture-for-products-of-K3-surfaces-October-4-2026/README.md); [history](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/history.md) also identifies Kuga–Satake withdrawal.
- [Paul-Lez/HodgeConjecture](https://github.com/Paul-Lez/HodgeConjecture) — formal statement project; [mathematical overview](https://paul-lez.github.io/HodgeConjecture/Overview/).
- [Mathlib4](https://github.com/leanprover-community/mathlib4) and [sphere-six-complex](https://github.com/deancureton/sphere-six-complex) — relevant infrastructure; not general Hodge proofs.

## Outside GitHub
- [Clay Mathematics Institute: official problem and Deligne description](https://www.claymath.org/millennium/hodge-conjecture/) — authoritative general target, still open.
- Yanki Lekili and Nick Sheridan, [Rigidity, flexibility, and a sign error](https://arxiv.org/abs/2610.30976), Oct 2026 — independent critique of the withdrawn AI construction. [PDF](https://arxiv.org/pdf/2610.30976).
- Salvatore Floccari and Lie Fu, [The Hodge conjecture for Weil fourfolds with discriminant 1 via singular OG6-varieties](https://doi.org/10.1016/j.matpur.2026.103876), Journal de Mathématiques Pures et Appliquées 210 (2026), 103876 — published research; restricted family.
- Salvatore Floccari, [K3 surfaces associated to varieties of generalized Kummer type](https://arxiv.org/abs/2501.02315) — [PDF](https://arxiv.org/pdf/2501.02315), restricted classes of K3 surfaces and Weil fourfolds.
- Mauro Varesco, [Hodge similarities, algebraic classes, and Kuga–Satake varieties](https://arxiv.org/abs/2304.02519) — [PDF](https://arxiv.org/pdf/2304.02519), specific K3 and hyperkähler cases.
- [OpenAI: Milne's rationality conjecture](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026) — related claim; indexed.

The bibliography is a starting collection, not exhaustive. Links to external papers are provided instead of unauthorized copies; inspect source licensing and version before mirroring.
