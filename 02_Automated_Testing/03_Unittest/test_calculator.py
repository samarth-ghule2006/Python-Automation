########################################################
# Testing Logic
########################################################

import unittest

from calculator import Addition
from calculator import Subtraction
from calculator import Multiplication
from calculator import Division

class TestCalculator(unittest.TestCase):
    
    def test_addition(self):
        self.assertEqual(Addition(10,20),30)
    
    def test_subtraction(self):
        self.assertEqual(Subtraction(20, 10), 10)

    def test_multiplication(self):
        self.assertEqual(Multiplication(10, 20), 200)

    def test_division(self):
        self.assertEqual(Division(20, 10), 2)


if __name__ == "__main__":
    unittest.main()