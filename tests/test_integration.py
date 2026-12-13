"""Samet'in ön işlemesi ile masaüstü analizinin birleştiği noktalar."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

from src import vision
from src.occupancy import Analyzer


class IntegrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = Analyzer()

    def test_solid_background_is_not_an_empty_lot(self):
        plain = np.full((594, 840, 3), 145, dtype=np.uint8)
        with self.assertRaisesRegex(ValueError, "Kontrast"):
            vision.rectify(plain)

    def test_invalid_corner_sets(self):
        cases = [
            [(0,0), (1,0), (1,0), (0,1)],
            [(-1,0), (1,0), (1,1), (0,1)],
            [(0,0), (0,1), (1,1), (1,0)],
            [(0,0), (1,0), (.2,.2), (0,1)],
        ]
        for corners in cases:
            with self.subTest(corners=corners), self.assertRaisesRegex(ValueError, "köşe"):
                vision.rectify(self.app.reference, corners)

    def test_copy_uses_calibration_by_content(self):
        source = self.app.raw / "DSC_9342.JPG"
        with TemporaryDirectory() as folder:
            copy = Path(folder) / "boş otopark.jpg"
            copy.write_bytes(source.read_bytes())
            frame = self.app.analyze(copy)
            np.testing.assert_array_equal(frame.warp, self.app.analyze(source).warp)
            labels, _ = frame.result("hybrid", self.app.thresholds["hybrid"])
            self.assertEqual(sum(labels.values()), 0)

    def test_same_name_different_content(self):
        source = self.app.raw / "DSC_9405.JPG"
        with TemporaryDirectory() as folder:
            copy = Path(folder) / "DSC_9342.JPG"
            copy.write_bytes(source.read_bytes())
            np.testing.assert_array_equal(self.app.analyze(copy).warp,
                                          self.app.analyze(source).warp)

    def test_disagreement(self):
        frame = self.app.analyze(self.app.raw / "DSC_9435.JPG")
        self.assertEqual(frame.disagreements(self.app.thresholds), ["P2"])
        frame = self.app.analyze(self.app.raw / "DSC_9405.JPG")
        self.assertEqual(frame.disagreements(self.app.thresholds), [])
