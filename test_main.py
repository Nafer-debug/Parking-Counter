import unittest
from main import calculate_parking


class ParkingTests(unittest.TestCase):

    def test_available_spaces(self):
        available, rate = calculate_parking(10, 6)
        self.assertEqual(available, 4)

    def test_empty_parking(self):
        available, rate = calculate_parking(10, 0)
        self.assertEqual(available, 10)

    def test_full_parking(self):
        available, rate = calculate_parking(10, 10)
        self.assertEqual(available, 0)

    def test_half_occupied(self):
        available, rate = calculate_parking(10, 5)
        self.assertEqual(available, 5)
        self.assertEqual(rate, 50.0)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            calculate_parking(10, 12)


if __name__ == "__main__":
    unittest.main()
