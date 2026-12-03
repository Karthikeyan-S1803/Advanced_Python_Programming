import unittest
from cal import add, sub, divide


class TestCal(unittest.TestCase):

    def test_add_true(self):
        self.assertEqual(add(5, 7), 12)

    def test_add_false(self):
        self.assertNotEqual(add(7, 8), 13)

    def test_add_type_error(self):
        with self.assertRaises(TypeError):
            add(2, "3")

    def test_sub(self):
        self.assertEqual(sub(10, 5), 5)

    def test_div(self):
        self.assertEqual(divide(10, 2), 5)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)