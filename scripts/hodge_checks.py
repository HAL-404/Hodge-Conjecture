"""Exact arithmetic tools for restricted research models, not Hodge proofs."""
from fractions import Fraction

def signed_trace_count(m: int, sign: int) -> int:
    """Count after adding m traces of orientation sign +/-1 to a count -m."""
    if type(m) is not int or m <= 0 or type(sign) is not int or sign not in (-1, 1):
        raise ValueError("positive integer m and sign +/-1 required")
    return -m + sign * m

def span_certificate(columns, target):
    """Return exact coefficients or a separating linear functional over Q.

    Inputs are column vectors and a target vector of equal length.
    Output is ('in_span', coefficients) or ('outside_span', witness).
    The latter satisfies y^T A = 0 and y^T target = 1.
    """
    b = list(map(Fraction, target))
    n, k = len(b), len(columns)
    cols = [list(map(Fraction, c)) for c in columns]
    if any(len(c) != n for c in cols):
        raise ValueError("inconsistent vector dimensions")
    a = [[cols[j][i] for j in range(k)] + [b[i]] +
         [Fraction(i == j) for j in range(n)] for i in range(n)]
    pivots = []
    row = 0
    for col in range(k):
        pivot = next((i for i in range(row, n) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        scale = a[row][col]
        a[row] = [x / scale for x in a[row]]
        for i in range(n):
            if i != row:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[row])]
        pivots.append(col)
        row += 1
    for r in a:
        if not any(r[:k]) and r[k]:
            return "outside_span", [x / r[k] for x in r[k+1:]]
    coeffs = [Fraction(0)] * k
    for i, j in enumerate(pivots):
        coeffs[j] = a[i][k]
    return "in_span", coeffs

if __name__ == "__main__":
    print("m, claimed count, corrected count")
    for m in range(1, 6):
        print(m, signed_trace_count(m, 1), signed_trace_count(m, -1))
