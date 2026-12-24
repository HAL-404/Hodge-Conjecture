import random
import unittest
from fractions import Fraction
from scripts.hodge_checks import signed_trace_count, span_certificate

class TraceTests(unittest.TestCase):
    def test_claimed_vs_corrected(self):
        for m in range(1, 1001):
            self.assertEqual(signed_trace_count(m, 1), 0)
            self.assertEqual(signed_trace_count(m, -1), -2*m)
            self.assertNotEqual(signed_trace_count(m, -1), 0)

    def test_invalid(self):
        for m, sign in [(0, 1), (-1, -1), (1, 0), (1, 2), (1.0, 1), (True, 1)]:
            with self.assertRaises(ValueError):
                signed_trace_count(m, sign)

class SpanTests(unittest.TestCase):
    def check_certificate(self, cols, b):
        status, cert = span_certificate(cols, b)
        if status == "in_span":
            self.assertEqual(len(cert), len(cols))
            self.assertEqual([sum(c[i]*x for c,x in zip(cols,cert)) for i in range(len(b))], b)
        else:
            self.assertEqual(len(cert), len(b))
            self.assertTrue(all(sum(x*y for x,y in zip(c,cert)) == 0 for c in cols))
            self.assertEqual(sum(x*y for x,y in zip(b,cert)), 1)
        return status

    def test_exact_rational(self):
        self.assertEqual(self.check_certificate([[2, 0],[0, 3]], [Fraction(1,3), 1]), "in_span")

    def test_proper_span(self):
        self.assertEqual(self.check_certificate([[1, 1]], [1, 0]), "outside_span")

    def test_empty_and_zero(self):
        self.assertEqual(self.check_certificate([], [0, 0]), "in_span")
        self.assertEqual(self.check_certificate([], [1, 0]), "outside_span")
        self.assertEqual(self.check_certificate([[]], []), "in_span")

    def test_random_certificates(self):
        rng = random.Random(433)
        for _ in range(400):
            n,k = rng.randrange(6),rng.randrange(6)
            cols = [[rng.randrange(-3,4) for _ in range(n)] for _ in range(k)]
            b = [rng.randrange(-3,4) for _ in range(n)]
            self.check_certificate(cols,b)

    def test_dimension(self):
        with self.assertRaises(ValueError):
            span_certificate([[1, 2]], [1])
