# Python - Data Structures: Lists, Tuples

## Description
Lists and tuples in Python: reading and changing elements by index,
copying a list, walking a list in reverse, building new lists with list
comprehensions, adding tuples, returning several values at once, deleting
items with `del`, and swapping two values with sequence unpacking.

## Files
| File | Description |
| --- | --- |
| `0-print_list_integer.py` | `print_list_integer(my_list=[])`: prints each integer on its own line |
| `1-element_at.py` | `element_at(my_list, idx)`: returns the element at `idx`, or `None` if `idx` is out of range |
| `2-replace_in_list.py` | `replace_in_list(my_list, idx, element)`: replaces an element in place |
| `3-print_reversed_list_integer.py` | `print_reversed_list_integer(my_list=[])`: prints the integers in reverse order |
| `4-new_in_list.py` | `new_in_list(my_list, idx, element)`: replaces an element in a copy of the list |
| `5-no_c.py` | `no_c(my_string)`: returns the string without any `c` or `C` |
| `6-print_matrix_integer.py` | `print_matrix_integer(matrix=[[]])`: prints a matrix, one row per line |
| `7-add_tuple.py` | `add_tuple(tuple_a=(), tuple_b=())`: adds the first two elements of two tuples, with 0 for missing ones |
| `8-multiple_returns.py` | `multiple_returns(sentence)`: returns the length and the first character of a string |
| `9-max_integer.py` | `max_integer(my_list=[])`: returns the biggest integer, or `None` for an empty list |
| `10-divisible_by_2.py` | `divisible_by_2(my_list=[])`: returns a list of `True` or `False` for each multiple of 2 |
| `11-delete_at.py` | `delete_at(my_list=[], idx=0)`: deletes the item at `idx` without `pop()` |
| `12-switch.py` | Swaps the values of `a` and `b` in one line |

An index that is negative or past the end of the list never raises an error:
the functions return `None`, the unchanged list, or a plain copy.

## Usage
```
$ python3 -c "print(__import__('7-add_tuple').add_tuple((1, 89), (1, )))"
(2, 89)
$ ./12-switch.py
a=10 - b=89
```
