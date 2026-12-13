import unittest

from src.evaluation import metrics


class MetricsTest(unittest.TestCase):
    def test_counts_and_rates(self):
        row = metrics([("110000", "101000")])
        self.assertEqual([row[k] for k in ("tp", "tn", "fp", "fn")], [1, 3, 1, 1])
        self.assertAlmostEqual(row["accuracy"], 4/6)
        for key in ("precision", "recall", "f1"):
            self.assertEqual(row[key], .5)
        self.assertEqual(row["macro_f1"], 1/6)
        self.assertEqual(row["mae"], 0)

    def test_frame_count_error(self):
        row = metrics([("111111", "111100"), ("111111", "111111")])
        self.assertEqual(row["mae"], 1)
        self.assertEqual(row["recall"], 10/12)
        self.assertEqual(row["precision"], 1)

    def test_empty_parking(self):
        row = metrics([("000000", "000000")])
        self.assertEqual(row["accuracy"], 1)
        self.assertEqual(row["f1"], 0)

    def test_invalid_labels(self):
        for pairs in ([], [("001000", "111")], [("000000", "01000x")]):
            with self.assertRaises(ValueError):
                metrics(pairs)
