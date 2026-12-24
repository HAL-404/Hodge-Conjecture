# External Mathematical Dependency Audit

## Objective

Independently verify that the cited mathematical
results justify their application in the revised
CM Hodge conjecture manuscript.

## Priority dependencies

- [ ] Weil (1964): global symplectic covariance
- [ ] Kudla (1994): metaplectic splitting
- [ ] Gross (1998): normalized Satake isomorphism
- [ ] Bergeron et al. (2016): theta constructions
- [ ] Bhatt et al. (2018): crystalline comparison
- [ ] Brinon and Conrad (2009): weak admissibility
- [ ] Hazama (2003): CM tensor reduction
- [ ] Milne (2017): Shimura variety foundations

## Acceptance criteria

For every dependency:

1. Locate the original reference.
2. Identify the exact theorem or equation.
3. Record its hypotheses.
4. Compare those hypotheses with the manuscript.
5. Verify the normalization conventions.
6. Identify any unsupported extension.
7. Record an independent conclusion.

## Status

Internal proof reconstruction remains incomplete.
No fatal mathematical defect has been established.
Satake Equation (6.5) has been independently verified.
The principal theorem is not yet certified.

## Strong approximation audit

Source:
J. S. Milne, Introduction to Shimura Varieties,
2017 revision, Theorem 4.16, page 48.

https://www.jmilne.org/math/xnotes/svi.pdf#page=48

Application: Lemma 6.1.

The restriction of scalars of the special-unitary
group is semisimple and simply connected.
The active SU(2,1) factor supplies noncompactness.

The required finite adelic coset is open.
Strong approximation supplies a rational
representative satisfying the local conditions.

Status: Citation and principal hypotheses verified.

The marked-lattice identification and global
metaplectic compatibility remain separate
proof obligations.

## Weil scalar phase audit

Source:
Andre Weil (1964), Sections IV.2-IV.4,
especially numbered sections 43-45.

The character defining the metaplectic double cover
restricts to the square character on the central circle.

For a scalar normalized substitution operator D(h),
Fourier conjugation takes D(h) to D(h^-1).

Character invariance under conjugation therefore gives:

chi(D(h)) = chi(D(h))^-1

Hence chi(D(h))^2 = 1.

If epsilon D(h) belongs to the double cover, then

epsilon^2 chi(D(h)) = 1.

Consequently epsilon^4 = 1.

The scalar phase is a root of unity and has zero
valuation at every finite prime.

Status:
Independent reconstruction of the local scalar
phase argument completed, conditional on Weil's
character construction and the Schrödinger formula.

Global rational pairing remains a separate obligation.
