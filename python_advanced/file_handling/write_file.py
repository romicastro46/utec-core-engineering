#!/usr/bin/env python3
"""Module for writing UTF-8 text files."""


def write_file(filename="", text=""):
    """Write text to a file and return the character count."""
    with open(filename, "w", encoding="utf-8") as file:
        return file.write(text)
