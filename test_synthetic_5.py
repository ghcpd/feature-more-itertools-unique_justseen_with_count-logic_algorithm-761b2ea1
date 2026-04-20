"""Regression test for unique_justseen returning empty results."""

from more_itertools import unique_justseen


def test_unique_justseen_basic():
    """unique_justseen should return one element per consecutive group."""
    result = list(unique_justseen('AAAABBBCCDAABBB'))
    assert result == ['A', 'B', 'C', 'D', 'A', 'B']
