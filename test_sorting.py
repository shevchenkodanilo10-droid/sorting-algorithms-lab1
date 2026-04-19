import pytest
from sorting import bubble_sort, binary_insertion_sort

def test_logic():
    data = [4, 1, 3, 2]
    expected = [1, 2, 3, 4]
    assert bubble_sort(data.copy()) == expected
    assert binary_insertion_sort(data.copy()) == expected

def test_empty():
    assert bubble_sort([]) == []

def test_negative():
    assert bubble_sort([0, -1, 5]) == [-1, 0, 5]