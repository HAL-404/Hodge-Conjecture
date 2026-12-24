"""Finite-field specialization multiplicity audit.

Proposition 5.5 of the revised CM paper.
Enumerates generic subspaces and classifies their
images modulo a distinguished line.

Does not verify group-scheme specialization.
"""

from itertools import product
from collections import Counter


def verify(q):
    if q < 2 or any(
        q % d == 0
        for d in range(2, int(q**0.5) + 1)
    ):
        raise ValueError("Prime required")

    vectors = [
        v for v in product(range(q), repeat=3)
        if next((x for x in v if x), 0) == 1
    ]

    def normalize(v):
        first = next(x for x in v if x)
        inv = pow(first, -1, q)
        return tuple(x * inv % q for x in v)

    # Distinguished line H = span(1,0,0).
    d1 = Counter()

    for a, b, c in vectors:
        if b == 0 and c == 0:
            d1[("connected",)] += 1
        else:
            d1[("etale",) + normalize((b,c))] += 1

    # Planes represented by their normal vectors.
    d2 = Counter()

    for a, b, c in vectors:
        if a == 0:
            # Plane contains H.
            line = normalize((c, -b % q))
            d2[("mixed",) + line] += 1
        else:
            # Projection to V/H is an isomorphism.
            d2[("etale_full",)] += 1

    assert d1[("connected",)] == 1
    assert d2[("etale_full",)] == q*q

    assert len(d1) == q+2
    assert len(d2) == q+2

    assert all(
        n == q for k,n in d1.items()
        if k[0] == "etale"
    )

    assert all(
        n == 1 for k,n in d2.items()
        if k[0] == "mixed"
    )

    assert sum(d1.values()) == q*q+q+1
    assert sum(d2.values()) == q*q+q+1

    return {
        "prime": q,
        "D1_branches": sum(d1.values()),
        "D2_branches": sum(d2.values()),
        "D1_kernel_classes": len(d1),
        "D2_kernel_classes": len(d2),
        "status": "PASS"
    }


if __name__ == "__main__":
    for q in [2,3,5,7,11,13,17,19,23,29,31]:
        print(verify(q))
