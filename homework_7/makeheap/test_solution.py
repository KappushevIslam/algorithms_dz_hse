import random
from collections import Counter

import pytest

from solution import makeheap, makeheap_n_log_n


def is_min_heap(arr: list[int]) -> bool:
    for i in range(1, len(arr)):
        if arr[(i - 1) // 2] > arr[i]:
            return False
    return True


def same_multiset(a: list[int], b: list[int]) -> bool:
    return Counter(a) == Counter(b)


def test_empty() -> None:
    for func in (makeheap, makeheap_n_log_n):
        data: list[int] = []
        assert func(data) == []
        assert is_min_heap(data)


def test_single_element() -> None:
    for func in (makeheap, makeheap_n_log_n):
        data: list[int] = [5]
        assert func(data) == [5]
        assert is_min_heap(data)


@pytest.mark.parametrize("heap", [[1, 2, 3, 4, 5, 6, 7], [1, 3, 2, 4, 6, 7, 5], [1]])
def test_already_heap(heap: list[int]) -> None:
    for func in (makeheap, makeheap_n_log_n):
        data: list[int] = list(heap)
        result: list[int] = func(data)
        assert is_min_heap(result)
        assert same_multiset(result, heap)


def test_descending_order() -> None:
    source: list[int] = [7, 6, 5, 4, 3, 2, 1]
    for func in (makeheap, makeheap_n_log_n):
        data: list[int] = list(source)
        result: list[int] = func(data)
        assert is_min_heap(result)
        assert same_multiset(result, source)


@pytest.mark.parametrize("data", [[4, 4, 4, 4], [5, 5, 3, 3, 7, 1, 1], [2, 2, 1]])
def test_duplicates(data: list[int]) -> None:
    for func in (makeheap, makeheap_n_log_n):
        work: list[int] = list(data)
        result: list[int] = func(work)
        assert is_min_heap(result)
        assert same_multiset(result, data)


def test_random_arrays() -> None:
    rng: random.Random = random.Random(7)
    for _ in range(5):
        source: list[int] = [rng.randint(0, 50) for _ in range(15)]
        for func in (makeheap, makeheap_n_log_n):
            work: list[int] = list(source)
            result: list[int] = func(work)
            assert is_min_heap(result)
            assert same_multiset(result, source)


def test_in_place_and_same_object() -> None:
    source: list[int] = [4, 1, 3, 2]
    data_linear: list[int] = list(source)
    data_nlogn: list[int] = list(source)
    assert makeheap(data_linear) is data_linear
    assert makeheap_n_log_n(data_nlogn) is data_nlogn
    assert is_min_heap(data_linear)
    assert is_min_heap(data_nlogn)
    assert same_multiset(data_linear, source)
    assert same_multiset(data_nlogn, source)
