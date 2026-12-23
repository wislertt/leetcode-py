import pytest

from leetcode_py import logged_test

from .helpers import assert_find_best_value, run_find_best_value
from .solution import Solution


class TestSumOfMutatedArrayClosestToTarget:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, target, expected",
        [
            ([4, 9, 3], 10, 3),
            ([2, 3, 5], 10, 5),
            ([60864, 25176, 27249, 21296, 20204], 56803, 11361),
            ([1], 1, 1),
            ([1], 100000, 1),
            ([100000], 1, 1),
            ([5, 5], 5, 2),
            ([5, 5], 7, 3),
            ([10, 10, 10, 10], 1, 0),
            ([1, 2, 3, 4, 5], 15, 5),
            ([1, 2, 3, 4, 5], 100, 5),
            ([9, 7, 5, 3, 1], 14, 3),
            ([2, 2, 2, 100], 50, 44),
            ([24, 19, 26], 2, 1),
            ([43, 37, 1, 49, 24], 104, 26),
            ([7, 35, 34, 24, 35, 41, 42, 9], 80, 11),
            ([45, 28, 20, 12, 23, 40, 24, 1, 23, 24, 29, 14], 22, 2),
        ],
    )
    def test_find_best_value(self, arr: list[int], target: int, expected: int):
        result = run_find_best_value(Solution, arr, target)
        assert_find_best_value(result, expected)

    @pytest.mark.parametrize(
        "arr, target, expected",
        [
            ([100000] * 10000, 100000, 10),
            ([1] * 10000, 100000, 1),
            (list(range(1, 10001)), 100000, 10),
            ([100000] * 10000, 5000, 0),
        ],
    )
    def test_find_best_value_near_limits(self, arr: list[int], target: int, expected: int):
        result = run_find_best_value(Solution, arr, target)
        assert_find_best_value(result, expected)
