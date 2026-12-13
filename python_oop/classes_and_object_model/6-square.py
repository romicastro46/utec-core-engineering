#!/usr/bin/env python3
"""Define a square with size and position properties."""


class Square:
    """Represent a printable square."""

    def __init__(self, size=0, position=(0, 0)):
        """Initialize the square size and position."""
        self.size = size
        self.position = position

    @property
    def size(self):
        """Return the square size."""
        return self.__size

    @size.setter
    def size(self, value):
        """Validate and update the square size."""
        if type(value) is not int:
            raise TypeError("size must be an integer")
        if value < 0:
            raise ValueError("size must be >= 0")
        self.__size = value

    @property
    def position(self):
        """Return the square position."""
        return self.__position

    @position.setter
    def position(self, value):
        """Validate and update the square position."""
        if (type(value) is not tuple or len(value) != 2
                or any(type(i) is not int or i < 0 for i in value)):
            raise TypeError(
                "position must be a tuple of 2 positive integers")
        self.__position = value

    def area(self):
        """Return the area of the square."""
        return self.__size * self.__size

    def my_print(self):
        """Print the square at its specified position."""
        print(self)

    def __str__(self):
        """Return the positioned square as a string."""
        if self.__size == 0:
            return ""
        row = " " * self.__position[0] + "#" * self.__size
        return "\n" * self.__position[1] + "\n".join(
            [row] * self.__size)
