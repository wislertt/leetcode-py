import pytest

from leetcode_py import logged_test

from .helpers import assert_make_array_increasing, run_make_array_increasing
from .solution import Solution


class TestMakeArrayStrictlyIncreasing:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr1, arr2, expected",
        [
            ([1, 5, 3, 6, 7], [1, 3, 2, 4], 1),
            ([1, 5, 3, 6, 7], [4, 3, 1], 2),
            ([1, 5, 3, 6, 7], [1, 6, 3, 3], -1),
            ([5], [1], 0),
            ([0, 0], [0], -1),
            ([0, 0], [1], 1),
            ([2, 1], [0], 1),
            ([1, 2, 3, 4], [9], 0),
            ([3, 3, 3], [3, 3, 3], -1),
            ([7, 7, 7, 7], [5, 6, 8, 9], 3),
            ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5], 4),
            ([10**9, 10**9], [0, 10**9], 1),
            ([10**9, 0], [10**9], -1),
            ([0, 11, 6, 1, 4, 3], [5, 4, 11, 10, 1, 0], 5),
            ([1, 10, 2, 11, 3, 12], [4, 5, 6, 7], 4),
            ([8, 1, 9, 2, 10, 3], [0, 4, 5, 9, 11, 12], 4),
            ([10, 0, 12, 11, 9, 1, 11], [15, 14, 10, 12, 19, 17, 2, 10, 13, 4, 6], 6),
            ([18, 8, 16, 6, 19, 6, 7], [10, 1, 11, 17, 10, 6, 12, 14, 15, 3], 6),
            ([20, 4, 0, 1, 2, 14, 3], [6, 9, 11, 4, 4, 14, 2, 2], -1),
            ([12, 0, 2, 16, 6, 3, 18], [5, 3, 7, 16, 2, 16, 2, 15, 10, 6, 12], 6),
        ],
    )
    def test_make_array_increasing(self, arr1: list[int], arr2: list[int], expected: int):
        result = run_make_array_increasing(Solution, arr1, arr2)
        assert_make_array_increasing(result, expected)

    @pytest.mark.parametrize(
        "arr1, arr2, expected",
        [
            (list(range(2000)), [0] * 2000, 0),
            (list(range(2000, 0, -1)), list(range(2000)), 1999),
            ([10**9] * 2000, list(range(1999, -1, -1)), 1999),
            ([10**9] * 2000, list(range(1998)), -1),
            ([i ^ 1 for i in range(2000)], list(range(0, 4000, 2)), 1000),
            ([i * 7919 % 2003 for i in range(2000)], [i * 499979 for i in range(2000)], 1998),
        ],
    )
    def test_make_array_increasing_near_limits(
        self, arr1: list[int], arr2: list[int], expected: int
    ):
        result = run_make_array_increasing(Solution, arr1, arr2)
        assert_make_array_increasing(result, expected)
