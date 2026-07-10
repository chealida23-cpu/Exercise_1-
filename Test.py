import unittest


# The code you want to test
def add_numbers(a, b):
    return a + b


# The test suite
class TestMathFunctions(unittest.TestCase):

    def test_add_positive(self):
        # Checks if 2 + 3 equals 5
        self.assertEqual(add_numbers(2, 3), 5)

    def test_add_negative(self):
        # Checks if -1 + -1 equals -2
        self.assertEqual(add_numbers(-1, -1), -2)


if __name__ == '__main__':
    unittest.main()
