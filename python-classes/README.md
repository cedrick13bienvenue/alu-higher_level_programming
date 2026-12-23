# Python - Classes and Objects

## Description
First steps with object-oriented programming in Python, built one task at a
time around a `Square` class: an empty class, a private attribute, validation
in `__init__`, a public method, properties with a getter and a setter, and
methods that print the square.

## Files
Each file builds on the previous one.

| File | What `Square` gains |
| --- | --- |
| `0-square.py` | An empty class |
| `1-square.py` | A private `size` set at creation, with no validation |
| `2-square.py` | `size` defaults to 0 and must be an integer that is 0 or more |
| `3-square.py` | `area()`: returns the area of the square |
| `4-square.py` | A `size` property: the setter does the validation |
| `5-square.py` | `my_print()`: prints the square with `#`, or an empty line if `size` is 0 |
| `6-square.py` | A `position` property, a tuple of 2 positive integers that moves the printed square |

## Validation
| Rule | Exception and message |
| --- | --- |
| `size` is not an integer | `TypeError`: `size must be an integer` |
| `size` is less than 0 | `ValueError`: `size must be >= 0` |
| `position` is not a tuple of 2 positive integers | `TypeError`: `position must be a tuple of 2 positive integers` |

## Usage
```
$ python3 -c "__import__('6-square').Square(3, (2, 1)).my_print()" | tr " " "_" | cat -e
$
__###$
__###$
__###$
```

`size` and `position` are private: they are stored as `_Square__size` and
`_Square__position`, and read or changed only through the properties.
