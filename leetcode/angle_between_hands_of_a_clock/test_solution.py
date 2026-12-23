import pytest

from leetcode_py import logged_test

from .helpers import assert_angle_clock, run_angle_clock
from .solution import Solution


class TestAngleBetweenHandsOfAClock:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "hour, minutes, expected",
        [
            (12, 30, 165),
            (3, 30, 75),
            (3, 15, 7.5),
            (12, 0, 0),
            (1, 0, 30),
            (6, 0, 180),
            (9, 0, 90),
            (11, 0, 30),
            (1, 57, 76.5),
            (4, 56, 172),
            (12, 59, 35.5),
            (1, 59, 65.5),
            (12, 1, 5.5),
            (6, 33, 1.5),
            (7, 0, 150),
            (8, 20, 130),
        ],
    )
    def test_angle_clock(self, hour: int, minutes: int, expected: float):
        result = run_angle_clock(Solution, hour, minutes)
        assert_angle_clock(result, expected)
