import pytest

from leetcode_py import logged_test

from .helpers import assert_number_ways, run_number_ways
from .solution import Solution


class TestNumberOfWaysToWearDifferentHatsToEachOther:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "hats, expected",
        [
            ([[3, 4], [4, 5], [5]], 1),
            ([[3, 5, 1], [3, 5]], 4),
            ([[1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4]], 24),
            ([[1]], 1),
            ([[40]], 1),
            ([[1], [1]], 0),
            ([[1], [2]], 1),
            ([[1, 2], [1, 2], [1, 2]], 0),
            ([[1, 2], [2, 3], [3, 1]], 2),
            ([[1, 40], [40, 1]], 2),
            ([[7, 8, 9]], 3),
            ([[5, 4, 3, 2, 1], [1], [2, 1]], 3),
            ([[1, 2, 3], [2, 3, 5, 6], [1, 3, 7, 9], [1, 8, 9], [2, 5, 7]], 111),
            ([[10, 20, 30], [10, 20, 30], [10, 20, 30]], 6),
        ],
    )
    def test_number_ways(self, hats: list[list[int]], expected: int):
        result = run_number_ways(Solution, hats)
        assert_number_ways(result, expected)

    @pytest.mark.parametrize(
        "hats, expected",
        [
            ([list(range(1, 41)) for _ in range(10)], 502474470),
            ([[i] for i in range(31, 41)], 1),
            ([list(range(1, 10)) for _ in range(10)], 0),
        ],
    )
    def test_number_ways_near_limits(self, hats: list[list[int]], expected: int):
        result = run_number_ways(Solution, hats)
        assert_number_ways(result, expected)
