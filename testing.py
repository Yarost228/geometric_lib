import unittest

import circle
import rectangle
import square
import triangle


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_zero_area(self):
        self.assertEqual(square.area(0), 0)


class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(3, 4), 12)



    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(6, 4), 12)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(1), 3.141592653589793)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(1), 6.283185307179586)


if __name__ == "__main__":
    unittest.main()