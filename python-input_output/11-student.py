#!/usr/bin/python3
"""Defines a Student class that can be saved and reloaded as JSON."""


class Student:
    """A student with a first name, a last name and an age."""

    def __init__(self, first_name, last_name, age):
        """Initialize the student.

        Args:
            first_name (str): The first name of the student.
            last_name (str): The last name of the student.
            age (int): The age of the student.
        """
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def to_json(self, attrs=None):
        """Return the dictionary of attributes of the student.

        Args:
            attrs (list): If a list of strings, only these attributes
                are returned. Otherwise all of them are.
        """
        if isinstance(attrs, list) and \
                all(isinstance(name, str) for name in attrs):
            return {k: v for k, v in self.__dict__.items() if k in attrs}
        return self.__dict__

    def reload_from_json(self, json):
        """Replace the attributes of the student with those in json.

        Args:
            json (dict): Attribute names mapped to their new values.
        """
        for key, value in json.items():
            setattr(self, key, value)
