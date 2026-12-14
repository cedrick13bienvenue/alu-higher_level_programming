# Python - Hello, World

## Description
First steps with Python: running a script or inline code from the shell,
printing text and variables, formatting numbers with f-strings, and reading
parts of a string with indexing and slicing.

## Files
| File | Description |
| --- | --- |
| `0-run` | Shell script that runs the Python file named in `$PYFILE` |
| `1-run_inline` | Shell script that runs the Python code stored in `$PYCODE` |
| `2-print.py` | Prints `"Programming is like building a multilingual puzzle` |
| `3-print_number.py` | Prints the integer in `number`, followed by `Battery street`, with an f-string |
| `4-print_float.py` | Prints the float in `number` with 2 digits after the decimal point |
| `5-print_string.py` | Prints a string 3 times, then its first 9 characters |
| `6-concat.py` | Joins `str1` and `str2` to print `Welcome to Holberton School!` |
| `7-edges.py` | Prints the first 3 letters, the last 2 letters, and the middle of a word |
| `8-concat_edges.py` | Builds `object-oriented programming with Python` from slices of a sentence |
| `9-easter_egg.py` | Prints The Zen of Python, by Tim Peters, in 31 characters |

## Usage
```
$ export PYFILE=main.py
$ ./0-run
$ export PYCODE='print(f"Best School: {88+10}")'
$ ./1-run_inline
Best School: 98
$ ./7-edges.py
First 3 letters: Hol
Last 2 letters: on
Middle word: olberto
```
