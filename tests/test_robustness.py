import unittest

import numpy as np

from tools.robustness import _scale, perturbations, soft_mask


class RobustnessTests(unittest.TestCase):
    def test_original_condition_leaves_image_unchanged(self):
        image = np.full((60, 80, 3), 120, np.uint8)
        mask = perturbations(image.shape[:2])["orijinal"]
        self.assertTrue(np.array_equal(_scale(image, mask), image))

    def test_shadow_darkens_only_inside_polygon(self):
        mask = soft_mask((100, 100), [(.6, 0), (1, 0), (1, 1), (.6, 1)], .5, blur=5)
        self.assertAlmostEqual(float(mask[50, 10]), 1.0, places=3)
        self.assertAlmostEqual(float(mask[50, 90]), 0.5, places=3)

    def test_scale_clips_to_valid_range(self):
        image = np.full((4, 4, 3), 250, np.uint8)
        bright = _scale(image, np.full((4, 4), 1.3, np.float32))
        self.assertEqual(bright.max(), 255)
        self.assertEqual(bright.dtype, np.uint8)


if __name__ == "__main__":
    unittest.main()
