import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_wpi, run_longest_wpi
from .solution import Solution


class TestLongestWellPerformingInterval:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "hours, expected",
        [
            ([9, 9, 6, 0, 6, 6, 9], 3),
            ([6, 6, 6], 0),
            ([9], 1),
            ([8], 0),
            ([0], 0),
            ([16], 1),
            ([8, 9], 1),
            ([9, 8], 1),
            ([9, 9, 9, 9], 4),
            ([8, 8, 9, 9, 9], 5),
            ([6, 6, 9], 1),
            ([6, 9, 9], 3),
            ([9, 6, 9, 6, 9, 6], 5),
            ([0, 0, 0, 16, 16, 0, 0], 3),
            ([6, 6, 6, 9, 9, 6, 9, 9], 7),
            ([0, 2, 4, 6, 8, 10, 12, 14, 16], 7),
            ([16, 14, 12, 10, 8, 6, 4, 2, 0], 7),
            ([3, 8, 11, 9, 5, 4, 4, 6, 4, 11, 10, 5], 3),
            ([3, 7, 5, 9, 11, 6, 7, 9, 7, 11, 10, 9, 8, 13, 11, 4], 15),
            ([10, 12, 4, 3, 7, 12, 4, 5, 9, 5, 11, 10, 3, 11, 11, 5, 7, 4, 6, 13], 15),
            ([12, 7, 8, 11, 9, 4, 5, 6, 10, 5, 7, 8, 4, 10, 11, 12, 4, 9, 9, 6, 10, 8, 13, 5], 15),
        ],
    )
    def test_longest_wpi(self, hours: list[int], expected: int):
        result = run_longest_wpi(Solution, hours)
        assert_longest_wpi(result, expected)
