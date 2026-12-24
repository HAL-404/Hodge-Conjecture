"""Exact rational normalization of a supplied nonzero scalar-span witness.

This models only the scalar-division step; it cannot construct a surface
or certify that input columns are actual algebraic cycle classes.
"""
from fractions import Fraction


def normalize_span_certificate(columns, target, scalar, scaled_coefficients):
    """Verify A*c = r*t, r != 0, and return c/r as a certificate A*(c/r)=t."""
    t = list(map(Fraction, target))
    r = Fraction(scalar)
    a = [list(map(Fraction, col)) for col in columns]
    c = list(map(Fraction, scaled_coefficients))
    if not r:
        raise ValueError("nonzero scalar required")
    if len(a) != len(c) or any(len(col) != len(t) for col in a):
        raise ValueError("incompatible dimensions")
    if any(sum(col[i]*x for col,x in zip(a,c)) != r*y
           for i,y in enumerate(t)):
        raise ValueError("scaled span witness is invalid")
    return [x/r for x in c]
