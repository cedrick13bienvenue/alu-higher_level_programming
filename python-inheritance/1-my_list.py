#!/usr/bin/python3
"""Defines MyList, a list that can print itself sorted."""


class MyList(list):
    """A list of ints with a method that prints it in ascending order."""

    def print_sorted(self):
        """Print the list sorted in ascending order, leaving it unchanged."""
        print(sorted(self))
