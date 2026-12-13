#!/usr/bin/env python3


def uppercase(str):
    result = []
    for c in str:
        if 97 <= ord(c) <= 122:
            result.append(chr(ord(c) - 32))
        else:
            result.append(c)
    print("{}".format("".join(result)))
