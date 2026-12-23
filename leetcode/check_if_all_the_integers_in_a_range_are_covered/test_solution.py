import pytest

from leetcode_py import logged_test

from .helpers import assert_is_covered, run_is_covered
from .solution import Solution


class TestCheckIfAllTheIntegersInARangeAreCovered:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "ranges, left, right, expected",
        [
            ([[1, 2], [3, 4], [5, 6]], 2, 5, True),
            ([[1, 10], [10, 20]], 21, 21, False),
            ([[1, 1]], 1, 1, True),
            ([[1, 1]], 2, 2, False),
            ([[50, 50]], 50, 50, True),
            ([[1, 50]], 1, 50, True),
            ([[2, 50]], 1, 50, False),
            ([[1, 49]], 1, 50, False),
            ([[1, 2], [4, 5]], 1, 5, False),
            ([[1, 2], [4, 5]], 4, 5, True),
            ([[5, 6], [1, 2], [3, 4]], 1, 6, True),
            ([[1, 3], [1, 3], [1, 3]], 1, 3, True),
            ([[1, 10], [3, 4]], 2, 9, True),
            ([[10, 20], [25, 30]], 15, 27, False),
            ([[7, 18], [3, 9], [8, 17], [14, 16], [7, 11], [12, 20]], 3, 8, True),
            ([[5, 20], [4, 7], [12, 15], [11, 15], [8, 17]], 4, 12, True),
            ([[4, 10], [6, 19], [8, 19], [6, 9], [8, 9], [1, 18]], 3, 14, True),
            ([[6, 18], [5, 19], [14, 15], [9, 18], [2, 8]], 7, 13, True),
        ],
    )
    def test_is_covered(self, ranges: list[list[int]], left: int, right: int, expected: bool):
        result = run_is_covered(Solution, ranges, left, right)
        assert_is_covered(result, expected)
