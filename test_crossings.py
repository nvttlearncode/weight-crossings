import unittest
from fractions import Fraction as F
from io import StringIO

from crossings import read_scores, winners


class CrossingTests(unittest.TestCase):
    def test_example(self):
        with open("example.csv") as stream:
            self.assertEqual(winners(read_scores(stream)), [
                (0, F(3, 10), "Express"),
                (F(3, 10), F(7, 10), "Balanced"),
                (F(7, 10), 1, "Budget"),
            ])

    def test_single_point_and_identical(self):
        scores = read_scores(StringIO(
            "option,a,b\nstart,1,0\nend,0,1\nx,1,0\ny,0,1\nz,.5,.5\nw,.5,.5"))
        self.assertEqual([name for lo, hi, name in winners(scores) if lo == hi], ["w", "z"])

    def test_constant_policy(self):
        scores = read_scores(StringIO("option,a,b\nstart,1,1\nend,3,3\na,1,1\nb,1,0"))
        self.assertEqual(winners(scores), [(0, 1, "a")])

    def test_invalid(self):
        for tail in ["end,0,0", "end,-1,2", "end,1,1\nx,1,1", "end,1", ""]:
            with self.subTest(tail=tail), self.assertRaises(ValueError):
                read_scores(StringIO("option,a,b\nstart,1,1\nx,0,1\n" + tail))
