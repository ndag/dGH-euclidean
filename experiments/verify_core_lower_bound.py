#!/usr/bin/env python3
"""Certify the planar labeled core bound using exact integer arithmetic.

Run from the repository root:
    python3 experiments/verify_core_lower_bound.py

No third-party packages or floating-point computations are used. Each mesh
test exhibits a pair or a nonobtuse triangle whose enclosing radius exceeds
1063/200. Appendix A supplies the angular covering and Lipschitz argument.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations


X = ((4, -3), (-1, 3), (-1, -5), (2, 4))
Y = ((5, 4), (-1, 4), (-2, 0), (2, -2))
N = 2000
MESH_BOUND = Fraction(1063, 200)
TARGET = Fraction(531, 100)
LIPSCHITZ_UPPER = 7
PAIRS = tuple(combinations(range(4), 2))
TRIPLES = tuple(combinations(range(4), 3))


def radius_witness(points, denominator, radius):
    """Return a witness that the enclosing radius of points/denominator > radius."""
    if denominator <= 0 or radius < 0:
        raise ValueError("Expected a positive denominator and nonnegative radius")
    distances = {
        (i, j): sum((points[i][axis] - points[j][axis]) ** 2 for axis in (0, 1))
        for i, j in PAIRS
    }
    numerator_squared = radius.numerator ** 2
    denominator_squared = radius.denominator ** 2
    scaled_threshold = numerator_squared * denominator ** 2

    for distance in distances.values():
        if denominator_squared * distance > 4 * scaled_threshold:
            return "pair"

    for i, j, k in TRIPLES:
        a, b, c = sorted((distances[i, j], distances[i, k], distances[j, k]))
        if a + b < c:
            continue  # An obtuse triangle is enclosed by its longest-side disk.
        area_term = 2 * (a * b + b * c + c * a) - a * a - b * b - c * c
        if area_term <= 0:
            continue
        # The squared circumradius is abc/(denominator^2 * area_term).
        if denominator_squared * a * b * c > scaled_threshold * area_term:
            return "triangle"
    return None


def self_test():
    collinear = ((0, 0), (4, 0), (2, 0), (1, 0))
    assert radius_witness(collinear, 1, Fraction(199, 100)) == "pair"
    assert radius_witness(collinear, 1, Fraction(2)) is None
    acute = ((0, 0), (4, 0), (2, 3), (2, 2))
    assert radius_witness(acute, 1, Fraction(21, 10)) == "triangle"
    assert radius_witness(acute, 1, Fraction(13, 6)) is None
    scaled = tuple((3 * x, 3 * y) for x, y in acute)
    assert radius_witness(scaled, 3, Fraction(21, 10)) == "triangle"
    obtuse = ((0, 0), (4, 0), (1, 1), (1, 1))
    assert radius_witness(obtuse, 1, Fraction(21, 10)) is None
    assert radius_witness(((0, 0),) * 4, 1, Fraction(0)) is None


def verify():
    self_test()
    if max(u * u + v * v for u, v in Y) != 41:
        raise AssertionError("The core coordinates have changed")
    if not 41 < LIPSCHITZ_UPPER ** 2:
        raise AssertionError("Invalid Lipschitz upper bound")
    lower_bound = MESH_BOUND - Fraction(LIPSCHITZ_UPPER, N)
    if not lower_bound > TARGET:
        raise AssertionError("Mesh correction is too large")
    if not TARGET ** 2 > 26:
        raise AssertionError("Target does not separate the Hilbert upper bound")

    for branch in (1, -1):
        counts = Counter()
        for k in range(N):
            denominator = N * N + k * k
            cosine = N * N - k * k
            sine = 2 * N * k
            if cosine * cosine + sine * sine != denominator * denominator:
                raise AssertionError("The rational matrix is not orthogonal")
            for quadrant in range(4):
                # Q = [[cosine, -branch*sine], [sine, branch*cosine]] / denominator.
                points = tuple(
                    (denominator * x - cosine * u + branch * sine * v,
                     denominator * y - sine * u - branch * cosine * v)
                    for (x, y), (u, v) in zip(X, Y)
                )
                witness = radius_witness(points, denominator, MESH_BOUND)
                if witness is None:
                    raise AssertionError(
                        "Uncertified mesh point: branch={}, quadrant={}, k={}"
                        .format(branch, quadrant, k)
                    )
                counts[witness] += 1
                cosine, sine = -sine, cosine
        total = sum(counts.values())
        if total != 4 * N:
            raise AssertionError("Incomplete mesh")
        print("Branch {:+d}: PASS, {} mesh points ({} pair, {} triangle witnesses)"
              .format(branch, total, counts["pair"], counts["triangle"]))

    print("Mesh radius bound: > {}".format(MESH_BOUND))
    print("Angular covering radius: <= 1/{}; Lipschitz constant: sqrt(41) < 7".format(N))
    print("Certified global bound: > {} > {} = 5.31".format(lower_bound, TARGET))
    print("PASS: the planar labeled value is > 5.31 > sqrt(26).")


if __name__ == "__main__":
    verify()
