# Simple Python Calculator

A lightweight command-line calculator written in Python supporting basic arithmetic operations (`+`, `-`, `*`, `/`, `%`, `**`).

## Features

- Interactive CLI prompt for binary arithmetic expressions (e.g. `5 + 3`, `-2.5 * 4`, `2 ** 3`)
- Clean number formatting (omits `.0` on whole numbers)
- Graceful error handling for invalid expressions and division/modulo by zero
- Unit tests using Python's built-in `unittest` module

## Requirements

- Python 3.10+

## Usage

Run the calculator:

```bash
python3 calculator.py
```

Example session:

```text
Simple Python Calculator
Supported operators: +, -, *, /, %, **
Enter an expression (e.g. 5 + 3), or 'q' to quit.

> 12 * 4
= 48
> 2 ** 5
= 32
> q
Goodbye!
```

## Running Tests

```bash
python3 -m unittest discover -v
```
