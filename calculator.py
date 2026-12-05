"""A simple command-line calculator supporting basic arithmetic operations."""

import math
import operator
import re
from typing import Callable

OPERATIONS: dict[str, Callable[[float, float], float]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "%": operator.mod,
    "**": operator.pow,
}

EXPRESSION_PATTERN = re.compile(
    r"^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*(\*\*|[+\-*/%])\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*$"
)


def calculate(left: float, op: str, right: float) -> float:
    """Evaluate a binary arithmetic operation."""
    if op not in OPERATIONS:
        supported = ", ".join(OPERATIONS)
        raise ValueError(f"Unsupported operator '{op}'. Choose from: {supported}")
    if op in ("/", "%") and right == 0:
        raise ZeroDivisionError("Cannot divide or take modulo by zero.")
    return OPERATIONS[op](left, right)


def parse_expression(text: str) -> tuple[float, str, float]:
    """Parse a binary arithmetic expression like '5 + 3' or '2.5*4'."""
    match = EXPRESSION_PATTERN.match(text)
    if not match:
        raise ValueError(
            "Invalid expression. Use the format '<number> <operator> <number>' (e.g. 5 + 3)."
        )
    left_str, op, right_str = match.groups()
    return float(left_str), op, float(right_str)


def format_number(value: float) -> str:
    """Format whole-number floats without a trailing '.0'."""
    if math.isfinite(value) and value.is_integer():
        return str(int(value))
    return f"{value:.12g}"


def main() -> None:
    """Run the interactive calculator prompt."""
    print("Simple Python Calculator")
    print(f"Supported operators: {', '.join(OPERATIONS)}")
    print("Enter an expression (e.g. 5 + 3), or 'q' to quit.\n")

    while True:
        try:
            raw = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not raw:
            continue
        if raw.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break

        try:
            left, op, right = parse_expression(raw)
            result = calculate(left, op, right)
            print(f"= {format_number(result)}")
        except (ValueError, ZeroDivisionError) as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
