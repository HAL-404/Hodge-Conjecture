"""Exact scalar-descent experiment over Q(sqrt(2),sqrt(3)).

Tests the trace-dual reconstruction mechanism.
Does not establish the Hodge-type hypotheses.
"""

from fractions import Fraction as Q
from itertools import product
import random

basis = [(0,0), (1,0), (0,1), (1,1)]
group = list(product([-1,1], repeat=2))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(c,a):
    return tuple(c*x for x in a)


def conjugate(a,s,t):
    return tuple(
        c*s**i*t**j
        for c,(i,j) in zip(a,basis)
    )


def multiply(a,b):
    out = [Q(0)]*4

    for x,(i,j) in zip(a,basis):
        for y,(k,l) in zip(b,basis):
            factor = 2**((i+k)//2)
            factor *= 3**((j+l)//2)

            index = basis.index(
                ((i+k)%2,(j+l)%2)
            )

            out[index] += x*y*factor

    return tuple(out)


def trace(a):
    return 4*a[0]


def unit(i):
    return tuple(
        Q(int(i==j)) for j in range(4)
    )


dual = [
    scale(Q(1,4),unit(0)),
    scale(Q(1,8),unit(1)),
    scale(Q(1,12),unit(2)),
    scale(Q(1,24),unit(3))
]


def run(trials=1000):
    for i in range(4):
        for j in range(4):
            assert trace(
                multiply(dual[i],unit(j))
            ) == int(i==j)

    rng = random.Random(20261223)

    for _ in range(trials):
        h = tuple(
            Q(rng.randint(-100,100),
              rng.randint(1,20))
            for _ in range(4)
        )

        for i in range(4):
            total = (Q(0),)*4

            for s,t in group:
                term = multiply(
                    conjugate(dual[i],s,t),
                    conjugate(h,s,t)
                )
                total = add(total,term)

            assert total == (
                h[i],Q(0),Q(0),Q(0)
            )

    print("Trace-dual identities: 16/16 PASS")
    print(f"Exact descent trials: {trials}/{trials} PASS")
    print(f"Coefficient recoveries: {4*trials} PASS")


if __name__ == "__main__":
    run()
