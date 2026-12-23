import pytest

from leetcode_py import logged_test

from .helpers import assert_highest_peak, run_highest_peak
from .solution import Solution


class TestMapOfHighestPeak:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "is_water, expected",
        [
            ([[0, 1], [0, 0]], [[1, 0], [2, 1]]),
            ([[0, 0, 1], [1, 0, 0], [0, 0, 0]], [[1, 1, 0], [0, 1, 1], [1, 2, 2]]),
            ([[1]], [[0]]),
            ([[1, 1], [1, 1]], [[0, 0], [0, 0]]),
            ([[1, 0, 0, 0, 0]], [[0, 1, 2, 3, 4]]),
            ([[0], [0], [1], [0], [0]], [[2], [1], [0], [1], [2]]),
            ([[1, 0, 0], [0, 0, 0], [0, 0, 0]], [[0, 1, 2], [1, 2, 3], [2, 3, 4]]),
            ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], [[2, 1, 2], [1, 0, 1], [2, 1, 2]]),
            (
                [[1, 0, 0, 1], [0, 0, 0, 0], [1, 0, 0, 1]],
                [[0, 1, 1, 0], [1, 2, 2, 1], [0, 1, 1, 0]],
            ),
            (
                [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]],
                [[5, 4, 3, 2], [4, 3, 2, 1], [3, 2, 1, 0]],
            ),
            ([[0, 0, 0], [1, 0, 1]], [[1, 2, 1], [0, 1, 0]]),
            (
                [[0, 1, 0, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]],
                [[1, 0, 1, 1, 2], [2, 1, 1, 0, 1], [3, 2, 2, 1, 0]],
            ),
            (
                [[0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 1]],
                [[3, 2, 1, 0], [2, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 0]],
            ),
            (
                [
                    [0, 1, 1, 1, 0, 0],
                    [0, 0, 0, 0, 1, 0],
                    [0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0],
                    [1, 0, 0, 1, 0, 0],
                ],
                [
                    [1, 0, 0, 0, 1, 2],
                    [2, 1, 1, 1, 0, 1],
                    [2, 2, 2, 2, 1, 2],
                    [1, 2, 2, 1, 2, 3],
                    [0, 1, 1, 0, 1, 2],
                ],
            ),
            (
                [[1, 0, 1], [0, 0, 0], [0, 0, 0], [0, 0, 0], [1, 1, 0], [0, 1, 0]],
                [[0, 1, 0], [1, 2, 1], [2, 2, 2], [1, 1, 2], [0, 0, 1], [1, 0, 1]],
            ),
        ],
    )
    def test_highest_peak(self, is_water: list[list[int]], expected: list[list[int]]):
        result = run_highest_peak(Solution, is_water)
        assert_highest_peak(result, is_water, expected)

    @pytest.mark.parametrize(
        "is_water, expected",
        [
            (
                [[1] + [0] * 999] + [[0] * 1000 for _ in range(999)],
                [[i + j for j in range(1000)] for i in range(1000)],
            ),
            ([[0] * 999 + [1]], [list(range(999, -1, -1))]),
            ([[1] * 1000 for _ in range(1000)], [[0] * 1000 for _ in range(1000)]),
        ],
    )
    def test_highest_peak_near_limits(self, is_water: list[list[int]], expected: list[list[int]]):
        result = run_highest_peak(Solution, is_water)
        assert_highest_peak(result, is_water, expected)
