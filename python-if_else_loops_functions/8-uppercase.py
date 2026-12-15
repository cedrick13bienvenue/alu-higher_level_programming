#!/usr/bin/python3
def uppercase(str):
    for c in str:
        code = ord(c)
        if ord('a') <= code <= ord('z'):
            code -= 32
        print("{:c}".format(code), end="")
    print("")
