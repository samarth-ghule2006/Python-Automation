########################################################
# Unittest Assertion Methods
########################################################

import unittest

class TestAssertion(unittest.TestCase):
    
    def test_equal(self):
        self.assertEqual(10+20, 30)
        
    def test_not_equal(self):
        self.assertNotEqual(10,20)
        
    def test_true(self):
        self.assertTrue(10>5)
        
    def test_false(self):
        self.assertFalse(10 < 5)

    def test_in(self):
        self.assertIn(20, [10, 20, 30])

    def test_is_none(self):
        self.assertIsNone(None)

    def test_greater(self):
        self.assertGreater(20, 10)


if __name__ == "__main__":
    unittest.main()