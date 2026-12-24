"""Finite representative-coordinate model of balanced CM sign lists.

Rows are types, columns are representative conjugate pairs. Each entry is
+1 or -1; the omitted conjugate coordinate is its negative.
No geometric realization or algebraic cycle is asserted here.
"""
from itertools import product


def _matrix(rows):
    rows = tuple(tuple(row) for row in rows)
    if rows:
        if any(len(row) != len(rows[0]) for row in rows):
            raise ValueError("ragged matrix")
        if any(type(x) is not int or x not in (-1, 1) for row in rows for x in row):
            raise ValueError("expected signs -1 or +1")
    return rows


def balance(rows):
    return tuple(map(sum, zip(*rows)))


def switch_path(source, target):
    """Return (column, row_i, row_j) swaps, preserving every column sum."""
    a, b = _matrix(source), _matrix(target)
    if len(a) != len(b) or (a and len(a[0]) != len(b[0])) or balance(a) != balance(b):
        raise ValueError("unequal shape or column balance")
    work = [list(row) for row in a]
    moves = []
    for c in range(len(a[0]) if a else 0):
        for i in range(len(a)):
            if work[i][c] != b[i][c]:
                j = next(j for j in range(i+1, len(a))
                         if work[j][c] == b[i][c] and work[j][c] != b[j][c])
                work[i][c], work[j][c] = work[j][c], work[i][c]
                moves.append((c, i, j))
    if tuple(map(tuple, work)) != b:
        raise AssertionError("construction failed")
    return moves


def replay(source, target, moves):
    """Independently check each move and final target; reject invalid moves."""
    a, b = _matrix(source), _matrix(target)
    if len(a) != len(b) or (a and len(a[0]) != len(b[0])):
        return False
    work = [list(row) for row in a]
    n, d = len(a), len(a[0]) if a else 0
    for c, i, j in moves:
        if not (0 <= c < d and 0 <= i < j < n):
            return False
        if work[i][c] == work[j][c]:
            return False
        work[i][c], work[j][c] = work[j][c], work[i][c]
        if balance(work) != balance(a):
            return False
    return tuple(map(tuple, work)) == b


def exhaustive(rows=3, cols=3):
    """Check every ordered pair with equal column balance for this finite size."""
    groups = {}
    for flat in product((-1, 1), repeat=rows * cols):
        matrix = tuple(flat[i*cols:(i+1)*cols] for i in range(rows))
        groups.setdefault(balance(matrix), []).append(matrix)
    pairs = max_moves = 0
    for group in groups.values():
        for a,b in product(group, repeat=2):
            path = switch_path(a,b)
            if not replay(a,b,path):
                raise AssertionError("invalid certificate")
            pairs += 1
            max_moves = max(max_moves, len(path))
    return {"rows": rows, "representative_coordinates": cols,
            "matrices": 2**(rows*cols), "balance_classes": len(groups),
            "ordered_pairs_checked": pairs, "max_moves": max_moves}


if __name__ == "__main__":
    print(exhaustive())
