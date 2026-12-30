#!/usr/bin/python3
"""Defines a function that builds Pascal's triangle."""


def pascal_triangle(n):
    """Return n rows of 1s, the edges of Pascal's triangle.

    An empty list is returned if n is 0 or less.
    """
    triangle = []
    for i in range(n):
        triangle.append([1] * (i + 1))
    return triangle
