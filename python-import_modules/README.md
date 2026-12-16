# Python - import & modules

## Description
Working with modules in Python: importing functions and variables from other
files, listing the names of a module with `dir()`, reading command line
arguments from `sys.argv`, and keeping code from running on import with
`if __name__ == "__main__":`.

## Files
| File | Description |
| --- | --- |
| `0-add.py` | Imports `add` from `add_0.py` and prints `1 + 2 = 3` |
| `1-calculation.py` | Imports `add`, `sub`, `mul` and `div` from `calculator_1.py` and prints each result for 10 and 5 |
| `2-args.py` | Prints the number of arguments, then each argument with its position |
| `3-infinite_add.py` | Prints the sum of all arguments, big numbers included |
| `4-hidden_discovery.py` | Prints the names defined in `hidden_4.pyc` that do not start with `__`, in alphabetical order |
| `5-variable_load.py` | Imports the variable `a` from `variable_load_5.py` and prints it |
| `add_0.py` | Provided module with `add(a, b)` |
| `calculator_1.py` | Provided module with `add`, `sub`, `mul` and `div` |
| `variable_load_5.py` | Provided module that sets `a = 98` |

`hidden_4.pyc` is not in the repository. Download it before running task 4:
```
$ curl -Lso "hidden_4.pyc" "https://github.com/alx-tools/0x02.py/raw/master/hidden_4.pyc"
```

## Usage
```
$ ./2-args.py Hello Welcome
2 arguments:
1: Hello
2: Welcome
$ ./3-infinite_add.py 79 10 -40 -300 89
-162
$ ./4-hidden_discovery.py
my_secret_santa
print_hidden
print_school
```
