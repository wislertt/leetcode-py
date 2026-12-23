import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_abs_difference, run_minimum_abs_difference
from .solution import Solution


class TestMinimumAbsoluteDifference:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([4, 2, 1, 3], [[1, 2], [2, 3], [3, 4]]),
            ([1, 3, 6, 10, 15], [[1, 3]]),
            ([3, 8, -10, 23, 19, -4, -14, 27], [[-14, -10], [19, 23], [23, 27]]),
            ([1, 2], [[1, 2]]),
            ([5, -5], [[-5, 5]]),
            ([1000000, -1000000], [[-1000000, 1000000]]),
            ([0, -1, 1], [[-1, 0], [0, 1]]),
            ([-3, -9, -6, -20], [[-9, -6], [-6, -3]]),
            ([10, 20, 30, 40, 50], [[10, 20], [20, 30], [30, 40], [40, 50]]),
            ([50, 40, 30, 20, 10], [[10, 20], [20, 30], [30, 40], [40, 50]]),
            ([100, 1, 50, 99, 2], [[1, 2], [99, 100]]),
            ([1, 100, 200, 300, 301], [[300, 301]]),
            ([10, 7, 4, 2, 0], [[0, 2], [2, 4]]),
            ([-1000000, 999999, 0, 1000000, -999999], [[-1000000, -999999], [999999, 1000000]]),
            ([40, 11, 26, 27, -8, 12, 95, -7], [[-8, -7], [11, 12], [26, 27]]),
        ],
    )
    def test_minimum_abs_difference(self, arr: list[int], expected: list[list[int]]):
        result = run_minimum_abs_difference(Solution, arr)
        assert_minimum_abs_difference(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([i * 7919 % 100000 for i in range(100000)], [[i, i + 1] for i in range(99999)]),
            (
                list(range(999980, -1000001, -20)),
                [[i, i + 20] for i in range(-1000000, 999980, 20)],
            ),
        ],
    )
    def test_minimum_abs_difference_near_limits(self, arr: list[int], expected: list[list[int]]):
        result = run_minimum_abs_difference(Solution, arr)
        assert_minimum_abs_difference(result, expected)
