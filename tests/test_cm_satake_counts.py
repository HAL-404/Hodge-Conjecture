import unittest

from scripts.cm_satake_counts import verify


class SatakeCountTests(unittest.TestCase):

    def test_small_fields(self):
        for q in [2, 3, 5, 7]:
            with self.subTest(q=q):
                self.assertTrue(verify(q)["verified"])

    def test_larger_fields(self):
        for q in [11, 13, 17, 19]:
            with self.subTest(q=q):
                self.assertTrue(verify(q)["verified"])

    def test_invalid_fields(self):
        for q in [0, 1, 4, 6, 9]:
            with self.subTest(q=q):
                with self.assertRaises(ValueError):
                    verify(q)


if __name__ == "__main__":
    unittest.main()
