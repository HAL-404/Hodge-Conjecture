import unittest
from scripts.cm_switches import switch_path, replay, exhaustive

class CMSwitchTests(unittest.TestCase):
    def test_exhaustive(self):
        self.assertEqual(exhaustive()["ordered_pairs_checked"], 8000)

    def test_reject_unbalanced(self):
        with self.assertRaises(ValueError):
            switch_path([[1]], [[-1]])

    def test_invalid_replay(self):
        self.assertFalse(replay([[1],[-1]], [[-1],[1]], [(0,0,0)]))
        self.assertFalse(replay([[1],[-1]], [[-1],[1]], []))

    def test_empty(self):
        self.assertEqual(switch_path([], []), [])
        self.assertTrue(replay([], [], []))
