#!/usr/bin/env python3
"""Print lowercase letters except e and q."""

for i in range(97, 123):
    if i != 101 and i != 113:
        print("{}".format(chr(i)), end="\n" if i == 122 else "")
