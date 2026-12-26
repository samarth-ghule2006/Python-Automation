########################################################
# Introduction to Unittest
########################################################

import unittest

def Addition(A,B):
    return A+B

class TestAddition(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(Addition(10,20),30)
        
    def test_negative_numbers(self):
        self.assertEqual(Addition(-10,-20),-30)
        
    def test_zero(self):
        self.assertEqual(Addition(0,0),0)
        
if __name__ == "__main__":
    unittest.main()