import random

import pytest

from solution import kth_largest, kth_largest_heapq


def check_both(nums: list[int], k: int, expected: int) -> None:
    assert kth_largest(nums, k) == expected
    assert kth_largest_heapq(nums, k) == expected


def test_statement_example_first():
    check_both([3, 2, 1, 5, 6, 4], 2, 5)


def test_statement_example_second():
    check_both([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4)


@pytest.mark.parametrize("nums,k,expected", [
    ([4, 1, 9], 1, 9),
    ([5, 4, 3, 2, 1], 1, 5),
    ([-5, -1, -3], 1, -1),
])
def test_k_first_is_maximum(nums, k, expected):
    check_both(nums, k, expected)


@pytest.mark.parametrize("nums,k,expected", [
    ([4, 1, 9], 3, 1),
    ([5, 4, 3, 2, 1], 5, 1),
    ([-5, -1, -3], 3, -5),
])
def test_k_last_is_minimum(nums, k, expected):
    check_both(nums, k, expected)


def test_duplicates_only():
    check_both([7, 7, 7, 7], 2, 7)


@pytest.mark.parametrize("nums,k,expected", [
    ([-5, -1, -3], 2, -3),
    ([-10, -20, -30, -5], 2, -10),
])
def test_negative_numbers(nums, k, expected):
    check_both(nums, k, expected)


@pytest.mark.parametrize("nums,k", [
    ([], 1),
    ([1, 2, 3], 0),
    ([1, 2, 3], 4),
    ([1, 2, 3], -1),
])
def test_invalid_k_raises(nums, k):
    with pytest.raises(ValueError):
        kth_largest(nums, k)
    with pytest.raises(ValueError):
        kth_largest_heapq(nums, k)


def test_input_not_mutated():
    nums = [3, 2, 1, 5, 6, 4]
    snapshot = list(nums)
    kth_largest(nums, 2)
    kth_largest_heapq(nums, 2)
    assert nums == snapshot


def test_manual_matches_heapq_seeded_random():
    rng = random.Random(17)
    nums = [rng.randint(-50, 50) for _ in range(30)]
    oracle = sorted(nums, reverse=True)
    for k in [1, 2, 15, 30]:
        assert kth_largest(nums, k) == oracle[k - 1]
        assert kth_largest_heapq(nums, k) == oracle[k - 1]
