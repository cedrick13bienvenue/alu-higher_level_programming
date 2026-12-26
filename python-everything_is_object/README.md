# Python - Everything is object

## Description
A closer look at how Python handles objects: `id()` and `type()`, the
difference between `==` and `is`, aliases, mutable and immutable types, and
what happens to an object when it is passed to a function. Most tasks are
one-line answers in a `.txt` file; task 19 is a short function.

## Files
| File | Question | Answer |
| --- | --- | --- |
| `0-answer.txt` | Function that gives the type of an object | `type` |
| `1-answer.txt` | Function that gives the identifier of an object | `id` |
| `2-answer.txt` | `a = 89`, `b = 100`: same object? | `No` |
| `3-answer.txt` | `a = 89`, `b = 89`: same object? | `Yes` |
| `4-answer.txt` | `a = 89`, `b = a`: same object? | `Yes` |
| `5-answer.txt` | `a = 89`, `b = a + 1`: same object? | `No` |
| `6-answer.txt` | `s2 = s1`, then `s1 == s2` | `True` |
| `7-answer.txt` | `s2 = s1`, then `s1 is s2` | `True` |
| `8-answer.txt` | Two equal string literals, `s1 == s2` | `True` |
| `9-answer.txt` | Two equal string literals, `s1 is s2` | `True` |
| `10-answer.txt` | Two equal list literals, `l1 == l2` | `True` |
| `11-answer.txt` | Two equal list literals, `l1 is l2` | `False` |
| `12-answer.txt` | `l2 = l1`, then `l1 == l2` | `True` |
| `13-answer.txt` | `l2 = l1`, then `l1 is l2` | `True` |
| `14-answer.txt` | `l2 = l1`, `l1.append(4)`, print `l2` | `[1, 2, 3, 4]` |
| `15-answer.txt` | `l2 = l1`, `l1 = l1 + [4]`, print `l2` | `[1, 2, 3]` |
| `16-answer.txt` | `n += 1` on an int inside a function | `1` |
| `17-answer.txt` | `n.append(4)` on a list inside a function | `[1, 2, 3, 4]` |
| `18-answer.txt` | `n = v` inside a function | `[1, 2, 3]` |
| `19-copy_list.py` | `copy_list(l)`: returns a copy of a list | |
| `20-answer.txt` | `a = ()`: a tuple? | `Yes` |
| `21-answer.txt` | `a = (1, 2)`: a tuple? | `Yes` |
| `22-answer.txt` | `a = (1)`: a tuple? | `No` |
| `23-answer.txt` | `a = (1, )`: a tuple? | `Yes` |
| `24-answer.txt` | `a = (1)`, `b = (1)`, `a is b` | `True` |
| `25-answer.txt` | `a = (1, 2)`, `b = (1, 2)`, `a is b` | `False` |
| `26-answer.txt` | `a = ()`, `b = ()`, `a is b` | `True` |
| `27-answer.txt` | Same `id` after `a = a + [5]`? | `No` |
| `28-answer.txt` | Same `id` after `a += [4]`? | `Yes` |

## Why
- `==` compares values; `is` compares identity, the same `id()`.
- Assignment never copies: `b = a` makes `b` a second name, an alias, for
  the same object.
- CPython creates the integers from -5 to 256 when it starts
  (`NSMALLNEGINTS` and `NSMALLPOSINTS`), so every `89` is the same object.
- Lists, dicts and sets are mutable: `append` and `+=` change the object in
  place, so every alias sees the change. `l1 + [4]` builds a new list instead.
- Ints, strings and tuples are immutable: `n += 1` binds `n` to a new object.
- Arguments are passed by assignment: the parameter is a new name for the
  caller's object. Mutating it is visible outside the function; rebinding it
  is not.
- `(1)` is just the int `1` in parentheses; the comma makes a tuple. The
  empty tuple is a single shared object.

## Usage
```
$ cat 19-main.py
#!/usr/bin/python3
copy_list = __import__('19-copy_list').copy_list

my_list = [1, 2, 3]
new_list = copy_list(my_list)
print(new_list == my_list)
print(new_list is my_list)
$ ./19-main.py
True
False
```

## Requirements
- Ubuntu 20.04 LTS, Python 3.8.5
- Python code follows `pycodestyle` 2.7
- Answer files are one line, with no shebang, and end with a new line
