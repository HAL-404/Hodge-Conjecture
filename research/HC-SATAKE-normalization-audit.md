# Satake normalization audit

## Source

The rational Hodge conjecture for CM abelian varieties
Revised manuscript
Proposition 6.3, Equation (6.5)

## Status

Symbolic discrepancy confirmed against extracted text.
Original printed coefficients awaiting visual verification.

## Independent reconstruction

Assuming unnormalized lattice characteristic functions:

T1 b0 = q^(1/2)(q+1)b0 + q^(5/2)b1

T2 b0 = q b0 + (q^3+q^2)b1

Dq b0 = q^(3/2)b1

## Extracted coefficients

T1: q^2 instead of q^(5/2)

T2: q^2+q instead of q^3+q^2

## Verification

scripts/cm_satake_normalization.py

Both reconstructed expressions reproduce the claimed
Satake symmetric-polynomial values.

Both alternative extracted expressions fail to reproduce
those values symbolically.

## Preliminary conclusion

Possible local normalization error or PDF extraction issue.

The independently reconstructed coefficients appear to
preserve the intended downstream Satake parameter.

This finding does not disprove the principal theorem.

## Outstanding obligations

- Inspect original printed equation.
- Confirm definitions of b0 and b1.
- Verify the local representation normalization.
- Determine whether a manuscript correction is required.
