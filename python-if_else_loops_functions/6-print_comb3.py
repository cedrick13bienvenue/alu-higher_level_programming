#!/usr/bin/python3
for tens in range(9):
    for units in range(tens + 1, 10):
        if tens == 8:
            print("{}{}".format(tens, units))
        else:
            print("{}{}, ".format(tens, units), end="")
