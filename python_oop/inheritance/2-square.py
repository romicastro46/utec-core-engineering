#!/usr/bin/env python3
"""Define a square with its own string representation."""

Rectangle = __import__('2-rectangle').Rectangle


class Square(Rectangle):
    """Represent a square with a private size."""

    def __init__(self, size):
        """Initialize and validate the square size."""
        self.integer_validator("size", size)
        super().__init__(size, size)
        self.__size = size

    def area(self):
        """Return the area of the square."""
        return self.__size * self.__size

    def __str__(self):
        """Return a readable square description."""
        return "[Square] {}/{}".format(self.__size, self.__size)
