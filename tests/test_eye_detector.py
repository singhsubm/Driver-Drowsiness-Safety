import unittest

from eye_detector import eye_aspect_ratio


class EyeAspectRatioTests(unittest.TestCase):
    def test_open_eye_landmarks_produce_expected_ratio(self):
        eye = [(0, 0), (1, 1), (2, 1), (3, 0), (2, -1), (1, -1)]
        self.assertAlmostEqual(eye_aspect_ratio(eye), 2 / 3)

    def test_closed_eye_landmarks_produce_zero_ratio(self):
        eye = [(0, 0), (1, 0), (2, 0), (3, 0), (2, 0), (1, 0)]
        self.assertEqual(eye_aspect_ratio(eye), 0.0)

    def test_rejects_wrong_number_of_landmarks(self):
        with self.assertRaises(ValueError):
            eye_aspect_ratio([(0, 0)] * 5)

    def test_rejects_zero_horizontal_width(self):
        eye = [(0, 0), (0, 1), (0, 1), (0, 0), (0, -1), (0, -1)]
        with self.assertRaises(ValueError):
            eye_aspect_ratio(eye)


if __name__ == '__main__':
    unittest.main()
