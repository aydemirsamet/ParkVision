import unittest

import cv2

from src import vision
from tools.verify import DATA, check_files


class OrientationTest(unittest.TestCase):
    def test_dataset(self):
        labels, corners, directions = check_files()
        for name in labels:
            with self.subTest(name=name):
                image = vision.read_image(DATA / "raw" / name)
                warp, _, direction = vision.rectify(image, corners.get(name))
                self.assertEqual(direction, directions[name])
                self.assertEqual(warp.shape[:2], (594, 840))
                self.assertEqual(vision.detect_orientation(warp), "right")
                rotated = cv2.rotate(warp, cv2.ROTATE_180)
                self.assertEqual(vision.detect_orientation(rotated), "left")

    def test_invalid_direction(self):
        image = vision.read_image(DATA / "raw" / "DSC_9346.JPG")
        with self.assertRaisesRegex(ValueError, "Yön"):
            vision.rectify(image, orientation="rigth")
