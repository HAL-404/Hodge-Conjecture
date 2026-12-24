import unittest
from fractions import Fraction
from scripts.cm_scalar import normalize_span_certificate as normalize

class ScalarTests(unittest.TestCase):
    def test_nonzero_fraction(self):
        self.assertEqual(normalize([[2,0],[0,3]],[1,-2],Fraction(3,5),
                                   [Fraction(3,10),Fraction(-2,5)]),
                         [Fraction(1,2),Fraction(-2,3)])

    def test_negative(self):
        self.assertEqual(normalize([[2]], [3], -4, [-6]), [Fraction(3,2)])

    def test_zero_rejected(self):
        with self.assertRaises(ValueError):
            normalize([[1]], [1], 0, [0])

    def test_false_witness_rejected(self):
        with self.assertRaises(ValueError):
            normalize([[1,0]], [0,1], 3, [3])

    def test_shape_rejected(self):
        with self.assertRaises(ValueError):
            normalize([[1,2]], [1], 1, [1])
