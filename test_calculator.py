"""Unit tests for the simple Python calculator."""

import unittest

from calculator import calculate, format_number, parse_expression


class TestCalculator(unittest.TestCase):
    def test_basic_operations(self) -> None:
        self.assertEqual(calculate(5, "+", 3), 8)
        self.assertEqual(calculate(5, "-", 3), 2)
        self.assertEqual(calculate(5, "*", 3), 15)
        self.assertEqual(calculate(6, "/", 3), 2)
        self.assertEqual(calculate(7, "%", 3), 1)
        self.assertEqual(calculate(2, "**", 3), 8)

    def test_division_and_modulo_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            calculate(10, "/", 0)
        with self.assertRaises(ZeroDivisionError):
            calculate(10, "%", 0)

    def test_unsupported_operator(self) -> None:
        with self.assertRaises(ValueError):
            calculate(1, "^", 2)

    def test_parse_expression(self) -> None:
        self.assertEqual(parse_expression("5 + 3"), (5.0, "+", 3.0))
        self.assertEqual(parse_expression("-2.5*4"), (-2.5, "*", 4.0))
        self.assertEqual(parse_expression("2 ** 3"), (2.0, "**", 3.0))
        self.assertEqual(parse_expression(".5 + .5"), (0.5, "+", 0.5))

    def test_parse_invalid_expression(self) -> None:
        for bad in ["hello", "5 +", "5 ^ 2", ""]:
            with self.assertRaises(ValueError):
                parse_expression(bad)

    def test_format_number(self) -> None:
        self.assertEqual(format_number(8.0), "8")
        self.assertEqual(format_number(2.5), "2.5")


if __name__ == "__main__":
    unittest.main()
