#!/usr/bin/env python3
"""Print numbers from 00 to 99."""

for i in range(100):
    print("{:02d}".format(i), end=", " if i < 99 else "\n")
