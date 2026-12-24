"""Gaussian theta-gradient isolation experiment.

Models the limiting mechanism in Proposition 4.5
using Z = i*t*I and the lattice Z^3.

This is a numerical model, not verification of the
full adelic or number-field theta construction.
"""

import math
from itertools import product


def norm(v):
    return math.sqrt(sum(x*x for x in v))


def gradient_term(x, t):
    weight = math.exp(
        -math.pi*t*sum(v*v for v in x)
    )
    return tuple(v*weight for v in x)


def gradient(x0, k, t, radius):
    total = [0.0]*len(x0)

    for m in product(
        range(-radius, radius+1),
        repeat=len(x0)
    ):
        x = tuple(
            a+k*b for a,b in zip(x0,m)
        )

        term = gradient_term(x,t)

        for j,v in enumerate(term):
            total[j] += v

    return tuple(total)


def run():
    basis = [
        (1,0,0),
        (0,1,0),
        (0,0,1)
    ]

    for t in [0.1,0.25,0.5,1.0]:
        for x0 in basis:
            target = gradient_term(x0,t)
            errors = []

            for k in [2,3,4,6,8,12,16]:
                result = gradient(x0,k,t,8)

                error = norm(tuple(
                    a-b for a,b
                    in zip(result,target)
                ))

                relative = error/norm(target)
                errors.append(relative)

                print({
                    "t": t,
                    "x0": x0,
                    "k": k,
                    "relative_error": relative
                })

            assert errors[-1] < 1e-10

    print("12 isolation experiments: PASS")


if __name__ == "__main__":
    run()
