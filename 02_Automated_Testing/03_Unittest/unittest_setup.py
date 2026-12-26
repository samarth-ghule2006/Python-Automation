########################################################
# Unittest Setup and Teardown
########################################################

import unittest


class TestList(unittest.TestCase):

    def setUp(self):

        self.Data = [10, 20, 30]

        print("Setup executed")

    def test_length(self):

        self.assertEqual(len(self.Data), 3)

    def test_append(self):

        self.Data.append(40)

        self.assertEqual(len(self.Data), 4)

    def tearDown(self):

        self.Data.clear()

        print("Teardown executed")


if __name__ == "__main__":
    unittest.main()