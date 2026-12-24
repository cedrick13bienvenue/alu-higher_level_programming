# Python - More Classes and Objects

## Description
More object-oriented programming in Python, built one task at a time around a
`Rectangle` class: properties with validation, `__str__` and `__repr__`,
`__del__`, class attributes, a static method and a class method. The project
ends with a backtracking solution to the N queens puzzle.

## Files
Each `Rectangle` file builds on the previous one.

| File | What `Rectangle` gains |
| --- | --- |
| `0-rectangle.py` | An empty class |
| `1-rectangle.py` | Private `width` and `height`, as properties whose setters validate the value |
| `2-rectangle.py` | `area()` and `perimeter()`; the perimeter is 0 if a side is 0 |
| `3-rectangle.py` | `__str__`: `print()` and `str()` draw the rectangle with `#` |
| `4-rectangle.py` | `__repr__`: returns `Rectangle(width, height)`, which `eval()` turns back into a rectangle |
| `5-rectangle.py` | `__del__`: prints `Bye rectangle...` when an instance is deleted |
| `6-rectangle.py` | Class attribute `number_of_instances`, counted up on creation and down on deletion |
| `7-rectangle.py` | Class attribute `print_symbol`, the symbol `str()` draws with; it can be any type |
| `8-rectangle.py` | Static method `bigger_or_equal(rect_1, rect_2)`: the rectangle with the bigger area, `rect_1` on a tie |
| `9-rectangle.py` | Class method `square(size=0)`: a new rectangle with `width == height == size` |
| `101-nqueens.py` | Prints every solution to the N queens puzzle |

## Validation
| Rule | Exception and message |
| --- | --- |
| `width` is not an integer | `TypeError`: `width must be an integer` |
| `width` is less than 0 | `ValueError`: `width must be >= 0` |
| `height` is not an integer | `TypeError`: `height must be an integer` |
| `height` is less than 0 | `ValueError`: `height must be >= 0` |
| `rect_1` is not a `Rectangle` | `TypeError`: `rect_1 must be an instance of Rectangle` |
| `rect_2` is not a `Rectangle` | `TypeError`: `rect_2 must be an instance of Rectangle` |

## Usage
```
$ cat 9-main.py
#!/usr/bin/python3
Rectangle = __import__('9-rectangle').Rectangle

my_square = Rectangle.square(5)
print("Area: {} - Perimeter: {}".format(my_square.area(), my_square.perimeter()))
print(my_square)
$ ./9-main.py
Area: 25 - Perimeter: 20
#####
#####
#####
#####
#####
Bye rectangle...
```

## N queens
`101-nqueens.py N` places one queen per row, trying each column and going
back a row when no column is safe. Each solution is printed as a list of
`[row, column]` pairs.

```
$ ./101-nqueens.py 4
[[0, 1], [1, 3], [2, 0], [3, 2]]
[[0, 2], [1, 0], [2, 3], [3, 1]]
```

| Input | Output (exit status 1) |
| --- | --- |
| Not exactly one argument | `Usage: nqueens N` |
| `N` is not an integer | `N must be a number` |
| `N` is less than 4 | `N must be at least 4` |

## Requirements
- Ubuntu 20.04 LTS, Python 3.8.5
- Code follows `pycodestyle` 2.7
- Every file starts with `#!/usr/bin/python3` and is executable
