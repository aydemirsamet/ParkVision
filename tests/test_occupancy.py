import unittest

import cv2
import numpy as np

from src.edge_detection import canny, new_edges
from src.morphology import morphology, combine
from src.occupancy import Analyzer, predict


class ImageTests(unittest.TestCase):
    def test_reference_and_new_edges(self):
        image = np.zeros((80, 80), np.uint8)
        image[:, 20:23] = 255
        original = canny(image)
        image[:, 55:60] = 255
        result = new_edges(canny(image), original)
        self.assertEqual(cv2.countNonZero(result[:, :40]), 0)
        self.assertGreater(cv2.countNonZero(result[:, 40:]), 0)

    def test_morphology(self):
        mask = np.zeros((48, 48), np.uint8)
        mask[10:38, 10:38] = 255
        mask[20, 20] = 0
        mask[3, 3] = 255
        clean = morphology(mask)
        self.assertEqual(clean[3, 3], 0)
        self.assertEqual(clean[20, 20], 255)

    def test_shadow_without_edges(self):
        blank = np.zeros((50, 50), np.uint8)
        shadow = np.full_like(blank, 255)
        self.assertFalse(combine(blank, shadow, blank, blank > 0).any())
        self.assertTrue(combine(shadow, blank, blank, blank > 0).all())

    def test_threshold(self):
        scores = {"P1": {"edge": .02}, "P2": {"edge": .019}}
        self.assertEqual(predict(scores, "edge", .02), {"P1": 1, "P2": 0})
        for method, threshold in [("other", .1), ("edge", -.1), ("edge", 1.01)]:
            with self.assertRaises(ValueError):
                predict(scores, method, threshold)

    def test_real_images(self):
        model = Analyzer()
        for name, expected in [("DSC_9346.JPG", "000000"), ("DSC_9405.JPG", "010001")]:
            frame = model.analyze(model.raw / name)
            for key, threshold in model.thresholds.items():
                labels, output = frame.result(key, threshold)
                self.assertEqual("".join(map(str, labels.values())), expected)
                self.assertEqual(output.shape, (649, 840, 3))
