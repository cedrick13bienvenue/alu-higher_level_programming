#!/usr/bin/python3
"""Defines a BaseGeometry class that can validate integers."""


class BaseGeometry:
    """The base class that geometry shapes are built on."""

    def area(self):
        """Raise an Exception, since a plain shape has no area yet."""
        raise Exception("area() is not implemented")

    def integer_validator(self, name, value):
        """Check that value is an integer greater than 0.

        Args:
            name (str): The name used in the error message.
            value (int): The value to check.

        Raises:
            TypeError: If value is not an integer.
            ValueError: If value is less than or equal to 0.
        """
        if type(value) is not int:
            raise TypeError("{} must be an integer".format(name))
        if value <= 0:
            raise ValueError("{} must be greater than 0".format(name))
