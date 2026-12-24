"""Exact symbolic verification of symplectic covariance.

Tests the J and K composition identities in genus two.
Requires SymPy.
Does not establish global Weil representation theory.
"""

import random
import sympy as sp

n = 2
I = sp.eye(n)
O = sp.zeros(n)
Omega = sp.BlockMatrix([[O,I],[-I,O]]).as_explicit()

rng = random.Random(20261223)


def symmetric():
    a,b,c = [rng.randint(-3,3) for _ in range(3)]
    return sp.Matrix([[a,b],[b,c]])


def upper(B):
    return sp.BlockMatrix([[I,B],[O,I]]).as_explicit()


def lower(C):
    return sp.BlockMatrix([[I,O],[C,I]]).as_explicit()


def symplectic():
    g = upper(symmetric()) * lower(symmetric())
    g = g * upper(symmetric())

    assert g.T * Omega * g == Omega
    return g


def blocks(g):
    return g[:n,:n],g[:n,n:],g[n:,:n],g[n:,n:]


def clean(M):
    return M.applyfunc(sp.simplify)


def action(g,Z):
    A,B,C,D = blocks(g)
    return clean((A*Z+B)*(C*Z+D).inv())


def J(g,Z):
    A,B,C,D = blocks(g)
    return clean(C*Z+D)


def K(g,Z):
    A,B,C,D = blocks(g)
    return clean(J(g,Z).inv()*C)


for trial in range(50):
    g1,g2 = symplectic(),symplectic()

    R = symmetric()
    H = sp.Matrix([[1,0],[1,2]])
    Y = H*H.T + I
    Z = R + sp.I*Y

    Z2 = action(g2,Z)
    J1 = J(g1,Z2)
    J2 = J(g2,Z)

    K1 = K(g1,Z2)
    K2 = K(g2,Z)

    assert clean(K1-K1.T) == O
    assert clean(K2-K2.T) == O

    assert clean(
        J(g1*g2,Z)-J1*J2
    ) == O

    assert clean(
        K(g1*g2,Z)
        - K2
        - J2.inv()*K1*J2.inv().T
    ) == O

    assert clean(
        action(g1*g2,Z)-action(g1,Z2)
    ) == O

print("Symplectic covariance trials: 50/50 PASS")
print("K symmetry checks: 100/100 PASS")
print("J composition checks: 50/50 PASS")
print("K composition checks: 50/50 PASS")
print("Fractional action checks: 50/50 PASS")
