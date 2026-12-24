"""Independent noncommutative operator audit.

Proposition 5.5, Equations (5.9) and (5.10).
Uses exact integer matrix arithmetic.

Does not establish the geometric multiset identities.
"""

import random


def add(a, b):
    return [
        [x + y for x, y in zip(r, s)]
        for r, s in zip(a, b)
    ]


def scale(k, a):
    return [[k*x for x in r] for r in a]


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b):
    return [
        [
            sum(x*y for x, y in zip(row, col))
            for col in zip(*b)
        ]
        for row in a
    ]


def comm(a, b):
    return sub(mul(a, b), mul(b, a))


def zero(a):
    return all(x == 0 for row in a for x in row)


def polynomial(q, x, y, z):
    x2 = mul(x, x)
    x3 = mul(x2, x)

    n1 = add(x, scale(q, y))
    n2 = add(mul(x, y), scale(q*q, z))
    n3 = mul(x, z)

    return add(
        sub(x3, mul(n1, x2)),
        sub(
            scale(q, mul(n2, x)),
            scale(q**3, n3)
        )
    )


def residual(q, x, y, z):
    return add(
        scale(q, mul(comm(x, y), x)),
        scale(q**3, comm(z, x))
    )


def run(trials=1000):
    rng = random.Random(20261223)

    def matrix():
        return [
            [rng.randint(-9, 9) for _ in range(3)]
            for _ in range(3)
        ]

    for _ in range(trials):
        q = rng.choice([2, 3, 5, 7, 11])
        x, y, z = matrix(), matrix(), matrix()

        assert polynomial(q, x, y, z) == \
            residual(q, x, y, z)

    # X commutes with Y and Z.
    # Y and Z do not commute with one another.
    x = [[2,0,0], [0,2,0], [0,0,3]]
    y = [[0,1,0], [0,0,0], [0,0,0]]
    z = [[0,0,0], [1,0,0], [0,0,0]]

    assert zero(comm(x, y))
    assert zero(comm(x, z))
    assert not zero(comm(y, z))
    assert zero(polynomial(5, x, y, z))

    # Deliberately violate X-Y commutation.
    x = [[1,0,0], [0,2,0], [0,0,3]]
    z = scale(0, x)

    assert not zero(comm(x, y))
    assert not zero(polynomial(5, x, y, z))

    # Deliberately violate X-Z commutation.
    z = y
    y = scale(0, x)

    assert not zero(comm(x, z))
    assert not zero(polynomial(5, x, y, z))

    return {
        "random_identity_trials": trials,
        "noncommutative_case": "PASS",
        "xy_negative_control": "PASS",
        "xz_negative_control": "PASS",
        "status": "PASS"
    }


if __name__ == "__main__":
    print(run())
