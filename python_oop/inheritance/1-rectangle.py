#!/usr/bin/env python3
"""Define a Rectangle class using inheritance."""

BaseGeometry = __import__('base_geometry').BaseGeometry


class Rectangle(BaseGeometry):
    """Represent a rectangle with private dimensions."""

    def __init__(self, width, height):
        """Initialize and validate the rectangle dimensions."""
        self.integer_validator("width", width)
        self.integer_validator("height", height)
        self.__width = width
        self.__height = height
