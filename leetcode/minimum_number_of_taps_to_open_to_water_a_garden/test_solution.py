import pytest

from leetcode_py import logged_test

from .helpers import assert_min_taps, run_min_taps
from .solution import Solution


class TestMinimumNumberOfTapsToOpenToWaterAGarden:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, ranges, expected",
        [
            (5, [3, 4, 1, 1, 0, 0], 1),
            (3, [0, 0, 0, 0], -1),
            (1, [0, 0], -1),
            (1, [1, 0], 1),
            (1, [0, 1], 1),
            (1, [100, 100], 1),
            (2, [1, 0, 1], 2),
            (2, [0, 1, 0], 1),
            (4, [1, 0, 0, 0, 1], -1),
            (7, [1, 2, 1, 0, 2, 1, 0, 1], 3),
            (8, [4, 0, 0, 0, 0, 0, 0, 0, 4], 2),
            (8, [0, 0, 0, 0, 4, 0, 0, 0, 0], 1),
            (6, [0, 1, 0, 1, 0, 1, 0], 3),
            (9, [0, 5, 0, 3, 3, 3, 1, 4, 0, 4], 2),
            (11, [3, 4, 3, 4, 3, 3, 0, 2, 4, 2, 1, 4], 2),
            (14, [0, 3, 2, 0, 3, 4, 2, 1, 0, 0, 3, 4, 0, 3, 0], 3),
            (14, [1, 2, 4, 2, 4, 2, 0, 1, 0, 1, 0, 2, 4, 1, 2], 2),
            (12, [2, 0, 2, 0, 2, 4, 0, 4, 0, 1, 0, 2, 1], 3),
        ],
    )
    def test_min_taps(self, n: int, ranges: list[int], expected: int):
        result = run_min_taps(Solution, n, ranges)
        assert_min_taps(result, expected)

    @pytest.mark.parametrize(
        "n, ranges, expected",
        [
            (10000, [0] * 10001, -1),
            (10000, [1] * 10001, 5000),
            (10000, [100] * 10001, 50),
            (10000, [100] + [0] * 10000, -1),
        ],
    )
    def test_min_taps_near_limits(self, n: int, ranges: list[int], expected: int):
        result = run_min_taps(Solution, n, ranges)
        assert_min_taps(result, expected)
