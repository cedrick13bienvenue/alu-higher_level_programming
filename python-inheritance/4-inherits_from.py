#!/usr/bin/python3
"""Defines a function that checks if an object's class is a subclass."""


def inherits_from(obj, a_class):
    """Return True if the class of obj is a strict subclass of a_class.

    The class of obj must inherit, directly or indirectly, a_class, and
    must not be a_class itself.
    """
    return isinstance(obj, a_class) and type(obj) is not a_class
