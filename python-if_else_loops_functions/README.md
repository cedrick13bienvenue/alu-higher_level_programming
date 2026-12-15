# Python - if/else, loops, functions

## Description
Control flow in Python: `if`, `elif` and `else`, `for` loops over `range`,
formatted printing without a new line, and first functions that return a
value.

## Files
| File | Description |
| --- | --- |
| `0-positive_or_negative.py` | Prints whether a random number is positive, zero, or negative |
| `1-last_digit.py` | Prints the last digit of a random number and how it compares to 5 and 0 |
| `2-print_alphabet.py` | Prints the lowercase alphabet with no new line |
| `3-print_alphabt.py` | Prints the lowercase alphabet without `q` and `e` |
| `4-print_hexa.py` | Prints 0 to 98 in decimal and in hexadecimal |
| `5-print_comb2.py` | Prints 00 to 99, separated by `, ` |
| `6-print_comb3.py` | Prints every combination of two different digits, smallest first |
| `7-islower.py` | `islower(c)`: returns `True` if `c` is a lowercase letter |
| `8-uppercase.py` | `uppercase(str)`: prints a string in uppercase, followed by a new line |
| `9-print_last_digit.py` | `print_last_digit(number)`: prints and returns the last digit of a number |
| `10-add.py` | `add(a, b)`: returns `a + b` |
| `11-pow.py` | `pow(a, b)`: returns `a` to the power of `b` |
| `12-fizzbuzz.py` | `fizzbuzz()`: prints 1 to 100 with Fizz, Buzz and FizzBuzz |

## Rules followed
- No module imported, except `random` in the two scripts that use it
- No `str.upper()` or `str.isupper()`: letters are converted with `ord()`
- Characters and numbers are produced by the loops, not stored in variables

## Usage
```
$ ./6-print_comb3.py
01, 02, 03, 04, 05, 06, 07, 08, 09, 12, 13, 14, 15, 16, 17, 18, 19, 23, ...
$ python3 -c "print(__import__('11-pow').pow(100, -2))"
0.0001
```
