import pytest
from uniq import unique


def test_unique_dedupe_table():
    got = unique([3, 1, 4, 1, 5, 9, 2, 6, 5, 3])
    assert got == [3, 1, 4, 5, 9, 2, 6]


def test_unique_empty():
    assert unique([]) == []


def test_unique_all_same():
    assert unique([1, 1, 1, 1]) == [1]


def test_unique_iterator_input():
    got = unique(iter([1, 2, 1]))
    assert got == [1, 2]


def test_unique_strings():
    got = unique(["a", "b", "a", "c", "b"])
    assert got == ["a", "b", "c"]