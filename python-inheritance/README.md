# Python - Inheritance

## Description
Inheritance in Python: listing what an object has with `dir()`, checking
classes with `type()`, `isinstance()` and `issubclass()`, subclassing a
built-in type, and building a small geometry hierarchy where each class
reuses and overrides its parent with `super()`.

## Files
| File | Description |
| --- | --- |
| `0-lookup.py` | `lookup(obj)`: returns the list of attributes and methods of an object |
| `1-my_list.py` | `MyList`: a `list` subclass with `print_sorted()`, which prints the list in ascending order |
| `2-is_same_class.py` | `is_same_class(obj, a_class)`: `True` only if `obj` is exactly an instance of `a_class` |
| `3-is_kind_of_class.py` | `is_kind_of_class(obj, a_class)`: `True` if `obj` is an instance of `a_class` or of a subclass |
| `4-inherits_from.py` | `inherits_from(obj, a_class)`: `True` only if the class of `obj` is a strict subclass of `a_class` |
| `5-base_geometry.py` | `BaseGeometry`: an empty class |
| `6-base_geometry.py` | `BaseGeometry.area()` raises `Exception: area() is not implemented` |
| `7-base_geometry.py` | `BaseGeometry.integer_validator(name, value)`: checks that `value` is an int greater than 0 |
| `8-rectangle.py` | `Rectangle(BaseGeometry)`: private `width` and `height`, validated with `integer_validator` |
| `9-rectangle.py` | `Rectangle` with `area()` and `__str__`: `[Rectangle] <width>/<height>` |
| `10-square.py` | `Square(Rectangle)`: a private `size` and its own `area()` |
| `11-square.py` | `Square` with `__str__`: `[Square] <width>/<height>` |
| `tests/1-my_list.txt` | Doctests for `MyList` |
| `tests/7-base_geometry.txt` | Doctests for `BaseGeometry` |

## Class hierarchy
```
object
├── list
│   └── MyList
└── BaseGeometry
    └── Rectangle
        └── Square
```

## Validation
| Rule | Exception and message |
| --- | --- |
| `value` is not an `int` (a `bool` is rejected too) | `TypeError`: `<name> must be an integer` |
| `value` is 0 or less | `ValueError`: `<name> must be greater than 0` |

## Usage
```
$ cat 11-main.py
#!/usr/bin/python3
Square = __import__('11-square').Square

s = Square(13)

print(s)
print(s.area())
$ ./11-main.py
[Square] 13/13
169
```

## Tests
```
python3 -m doctest ./tests/*
```

## Requirements
- Ubuntu 20.04 LTS, Python 3.8.5
- Code follows `pycodestyle` 2.7
- Every module, class and function has a docstring
