# Python - Input/Output

## Description
Reading and writing files in Python with the `with` statement, and moving
data between Python objects and JSON: serializing objects to strings and
files, loading them back, and giving a class its own JSON representation.

## Files
| File | Description |
| --- | --- |
| `0-read_file.py` | `read_file(filename="")`: prints the content of a UTF-8 text file |
| `1-write_file.py` | `write_file(filename="", text="")`: writes text to a file, replacing its content, and returns the number of characters written |
| `2-append_write.py` | `append_write(filename="", text="")`: appends text to a file, creating it if needed, and returns the number of characters added |
| `3-to_json_string.py` | `to_json_string(my_obj)`: returns the JSON string of an object |
| `4-from_json_string.py` | `from_json_string(my_str)`: returns the object a JSON string represents |
| `5-save_to_json_file.py` | `save_to_json_file(my_obj, filename)`: writes an object to a file as JSON |
| `6-load_from_json_file.py` | `load_from_json_file(filename)`: returns the object stored in a JSON file |
| `7-add_item.py` | Adds its command line arguments to the list saved in `add_item.json` |
| `8-class_to_json.py` | `class_to_json(obj)`: returns the attribute dictionary of an object, ready for JSON |
| `9-student.py` | `Student` with `to_json()` |
| `10-student.py` | `Student.to_json(attrs=None)`: only the attributes named in `attrs`, if it is a list of strings |
| `11-student.py` | `Student.reload_from_json(json)`: replaces the attributes with those in a dictionary |
| `12-pascal_triangle.py` | `pascal_triangle(n)`: returns Pascal's triangle of `n` rows as a list of lists |

## Usage
```
$ ./7-add_item.py
$ cat add_item.json ; echo ""
[]
$ ./7-add_item.py Best School
$ ./7-add_item.py 89 Python C
$ cat add_item.json ; echo ""
["Best", "School", "89", "Python", "C"]
```

```
$ cat 12-main.py
#!/usr/bin/python3
pascal_triangle = __import__('12-pascal_triangle').pascal_triangle

for row in pascal_triangle(5):
    print("[{}]".format(",".join([str(x) for x in row])))
$ ./12-main.py
[1]
[1,1]
[1,2,1]
[1,3,3,1]
[1,4,6,4,1]
```

## Serialization round trip
`Student.to_json()` turns a student into a dictionary, `save_to_json_file`
writes it to disk, `load_from_json_file` reads it back, and
`reload_from_json` puts the values back into a `Student`, so no information
is lost on the way.

## Requirements
- Ubuntu 20.04 LTS, Python 3.8.5
- Code follows `pycodestyle` 2.7
- Every module, class and function has a docstring
