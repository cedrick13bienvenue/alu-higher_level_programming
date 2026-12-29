#!/usr/bin/python3
"""Defines a BaseGeometry class with an area method still to write."""


class BaseGeometry:
    """The base class that geometry shapes are built on."""

    def area(self):
        """Raise an Exception, since a plain shape has no area yet."""
        raise Exception("area() is not implemented")
