# Python - Exceptions

## Description
Handling errors in Python: catching exceptions with `try` and `except`,
running clean-up code with `finally`, letting an exception go through when
the caller should see it, and raising built-in exceptions.

## Files
| File | Description |
| --- | --- |
| `0-safe_print_list.py` | `safe_print_list(my_list=[], x=0)`: prints up to `x` elements on one line and returns how many were printed |
| `1-safe_print_integer.py` | `safe_print_integer(value)`: prints `value` with `"{:d}"` and returns `True`, or returns `False` if it is not an integer |
| `2-safe_print_list_integers.py` | `safe_print_list_integers(my_list=[], x=0)`: prints the integers among the first `x` elements and skips the rest; an `IndexError` goes through if `x` is too big |
| `3-safe_print_division.py` | `safe_print_division(a, b)`: returns `a / b`, or `None` on a division by 0, and prints the result in `finally` |
| `4-list_division.py` | `list_division(my_list_1, my_list_2, list_length)`: divides two lists element by element, with 0 and a message for each failed division |
| `5-raise_exception.py` | `raise_exception()`: raises a `TypeError` |
| `6-raise_exception_msg.py` | `raise_exception_msg(message="")`: raises a `NameError` with `message` |

## Exceptions handled
| Exception | When |
| --- | --- |
| `IndexError` | An index is past the end of a list |
| `ValueError`, `TypeError` | `"{:d}"` gets a value that is not an integer |
| `ZeroDivisionError` | A division by 0 |
| `TypeError` | A division with a value that is not a number |

## Usage
```
$ python3 -c "print(__import__('4-list_division').list_division([10, 8, 4, 4], [2, 0, 'H', 2, 7], 5))"
division by 0
wrong type
out of range
[5.0, 0, 0, 2.0, 0]
```
