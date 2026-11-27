import random

import pytest

from solution import heapsort, merge_sort


@pytest.mark.parametrize("data,expected", [
    ([], []),
    ([1], [1]),
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
    ([3, 1, 2], [1, 2, 3]),
    ([2, 2, 1, 3, 2], [1, 2, 2, 2, 3]),
])
def test_heapsort_basic(data, expected):
    assert heapsort(data) == expected


def test_heapsort_negatives():
    # вход содержит отрицательные значения и ноль
    assert heapsort([-5, 0, -1, 3, -3]) == [-5, -3, -1, 0, 3]


def test_heapsort_random_seeded():
    # фиксированный генератор дает воспроизводимый вход
    rng = random.Random(7)
    data = [rng.randint(-1000, 1000) for _ in range(200)]
    assert heapsort(list(data)) == sorted(data)


def test_heapsort_returns_same_object():
    # результат имеет тот же id, что вход
    data = [3, 1, 2]
    result = heapsort(data)
    assert result is data


def test_heapsort_mutates_caller():
    # вызов меняет список вызывающей стороны
    data = [4, 1, 3, 2]
    heapsort(data)
    assert data == [1, 2, 3, 4]


def test_heapsort_two_elements():
    assert heapsort([2, 1]) == [1, 2]


def test_heapsort_all_equal():
    assert heapsort([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_heapsort_large_sorted_tail():
    # вход включает длинный отсортированный хвост
    data = [9, 1, 2, 3, 4, 5, 6, 7, 8]
    assert heapsort(data) == [1, 2, 3, 4, 5, 6, 7, 8, 9]


@pytest.mark.parametrize("data", [
    [],
    [1],
    [3, 1, 2],
    [5, 4, 3, 2, 1],
    [2, 2, 1, 3, 2],
    [-5, 0, -1, 3, -3],
    [4, 1, 3, 2, 6, 5],
])
def test_merge_matches_heap(data):
    # обе функции дают одинаковый выход на одном входе
    assert merge_sort(list(data)) == heapsort(list(data))
