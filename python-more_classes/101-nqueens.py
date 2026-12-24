#!/usr/bin/python3
"""Prints every way to place N non-attacking queens on an NxN board."""
import sys


def solve(n, row, cols, board):
    """Place a queen on each row from row onward and print each solution.

    Args:
        n (int): The size of the board.
        row (int): The row to place a queen on next.
        cols (list): The column of the queen already on each earlier row.
        board (list): The [row, column] pairs placed so far.
    """
    if row == n:
        print(board)
        return
    for col in range(n):
        if all(c != col and abs(c - col) != row - r
               for r, c in enumerate(cols)):
            cols.append(col)
            board.append([row, col])
            solve(n, row + 1, cols, board)
            cols.pop()
            board.pop()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: nqueens N")
        sys.exit(1)
    try:
        n = int(sys.argv[1])
    except ValueError:
        print("N must be a number")
        sys.exit(1)
    if n < 4:
        print("N must be at least 4")
        sys.exit(1)
    solve(n, 0, [], [])
