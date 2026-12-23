import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_altitude, run_largest_altitude
from .solution import Solution


class TestFindTheHighestAltitude:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "gain, expected",
        [
            ([-5, 1, 5, 0, -7], 1),
            ([-4, -3, -2, -1, 4, 3, 2], 0),
            ([1], 1),
            ([-1], 0),
            ([0], 0),
            ([100], 100),
            ([-100], 0),
            ([0, 0, 0, 0], 0),
            ([1, 2, 3, 4, 5], 15),
            ([-1, -2, -3], 0),
            ([5, 5, -5, -5], 10),
            ([10, -20, 15], 10),
            ([-50, 100, -100, 60], 50),
            ([-37, -70, 36, -22, -16, 77], 0),
            ([2, 16, 54, -64, 23, 58, -10, -8, -17], 89),
            ([3, 1, 58, -96, -83, 50, -42, -31, -58, -65, -24, -36], 62),
        ],
    )
    def test_largest_altitude(self, gain: list[int], expected: int):
        result = run_largest_altitude(Solution, gain)
        assert_largest_altitude(result, expected)

    @pytest.mark.parametrize(
        "gain, expected",
        [([100] * 100, 10000), ([-100] * 100, 0), ([100] * 50 + [-100] * 50, 5000)],
    )
    def test_largest_altitude_near_limits(self, gain: list[int], expected: int):
        result = run_largest_altitude(Solution, gain)
        assert_largest_altitude(result, expected)
