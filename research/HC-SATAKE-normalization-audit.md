# Independent Satake Normalization Audit

## Source

The rational Hodge conjecture for CM abelian varieties
OpenAI, revised manuscript
Proposition 6.3, Equation (6.5), page 39

## Final status

RESOLVED: ORIGINAL MANUSCRIPT CORRECT

## Investigation

PDF text extraction obscured the grouping parentheses
in Equation (6.5), creating an apparent discrepancy
in the normalization coefficients.

Independent lattice counting and symbolic arithmetic
produced the following expanded expressions:

T1 b0 = q^(1/2)(q+1)b0 + q^(5/2)b1

T2 b0 = q b0 + (q^3+q^2)b1

T3 b0 = Dq b0

## Primary-source confirmation

Visual inspection of the original PDF established
that Equation (6.5) actually reads:

T1 b0 = q^(1/2)((q+1)b0 + q^2 b1)

T2 b0 = q(b0 + (q^2+q)b1)

T3 b0 = Dq b0

These expressions are identical to the independently
reconstructed expanded expressions.

## Verification

- Radial basis definitions confirmed.
- Normalized representation confirmed.
- Lattice incidence counts independently replicated.
- Symbolic polynomial substitution passed.
- Original printed equation visually confirmed.

## Conclusion

No manuscript correction is required for Equation (6.5).

The apparent discrepancy resulted from PDF text
extraction, not a mathematical error.

This audit verifies the local normalization calculation.
It does not independently certify all of Proposition 6.3
or the principal CM Hodge theorem.
