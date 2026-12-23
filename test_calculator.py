import unittest
from calculator import addition, subtraction

class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(addition(10, 5), 15)

    def test_subtraction(self):
        self.assertEqual(subtraction(10, 5), 5)

    def test_addition_negative(self):
        self.assertEqual(addition(-5, 3), -2)

if __name__ == "__main__":
    unittest.main()