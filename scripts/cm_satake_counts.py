"""Independent finite-field incidence replication.

OpenAI revised CM paper:
Proposition 6.3, Equation (6.5).

Verifies combinatorial coefficients, not the
full Satake or theta correspondence.
"""

from itertools import product
import json


def is_prime(q):
    return q >= 2 and all(
        q % d for d in range(2, int(q**0.5) + 1)
    )


def verify(q):
    if not is_prime(q):
        raise ValueError("q must be prime")

    representatives = [
        v for v in product(range(q), repeat=3)
        if next((x for x in v if x), 0) == 1
    ]

    # Each representative defines a unique line.
    lines = set(representatives)

    # Each representative also defines a unique
    # plane through its linear functional.
    normals = set(representatives)

    # Fixed nonzero vector (1, 0, 0).
    incident_planes = sum(
        a == 0 for a, b, c in normals
    )

    incident_lines = sum(
        b == 0 and c == 0 for a, b, c in lines
    )

    assert len(lines) == q*q + q + 1
    assert len(normals) == q*q + q + 1
    assert incident_planes == q + 1
    assert incident_lines == 1

    return {
        "q": q,
        "lines": len(lines),
        "planes": len(normals),
        "incident_planes": incident_planes,
        "incident_lines": incident_lines,
        "verified": True,
    }


if __name__ == "__main__":
    primes = [2, 3, 5, 7, 11, 13, 17, 19]
    print(json.dumps(
        [verify(q) for q in primes],
        indent=2
    ))
