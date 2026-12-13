import unittest

import cv2
import numpy as np

from src import vision
from tools.check_slots import dividers, measure, paper_group


class SlotTest(unittest.TestCase):
    def test_group_boundaries(self):
        self.assertEqual([paper_group(i) for i in (60, 61, 70, 71)],
                         ["A3", "belirsiz", "belirsiz", "A4_tahmini"])

    def test_geometry(self):
        box = vision.SLOTS["P1"]
        for dx, dy in [(0, 0), (15, -10)]:
            lines = [np.float32([[524 + dx, y + dy], [764 + dx, y + dy]])
                     for y in (81, 225)]
            iou, x, y = measure(box, lines)
            intersection = (240 - abs(dx)) * (144 - abs(dy))
            self.assertAlmostEqual(iou, intersection / (2 * 240 * 144 - intersection))
            self.assertEqual((x, y), (dx, dy))
            self.assertIsNone(measure(box, lines[:1]))
            self.assertIsNone(measure(box, lines + lines[:1]))

    def test_six_slots(self):
        image = np.full((594, 840, 3), 90, np.uint8)
        self.assertEqual(dividers(image), [])
        for x in (44, 524):
            for y in (81, 225, 369, 513):
                cv2.line(image, (x, y), (x+240, y), (220, 220, 220), 3)
        lines = dividers(image)
        for key, box in vision.SLOTS.items():
            with self.subTest(slot=key):
                self.assertGreater(measure(box, lines)[0], 0.95)
