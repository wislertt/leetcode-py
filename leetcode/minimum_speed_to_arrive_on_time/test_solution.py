import pytest

from leetcode_py import logged_test

from .helpers import assert_min_speed_on_time, run_min_speed_on_time
from .solution import Solution


class TestMinimumSpeedToArriveOnTime:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "dist, hour, expected",
        [
            ([1, 3, 2], 6, 1),
            ([1, 3, 2], 2.7, 3),
            ([1, 3, 2], 1.9, -1),
            ([5], 1, 5),
            ([1], 1, 1),
            ([100000], 1, 100000),
            ([100000], 1000000000, 1),
            ([1, 1], 1, -1),
            ([1, 1], 1.01, 100),
            ([1, 1, 100000], 2.01, 10000000),
            ([1, 1, 100000], 2, -1),
            ([5, 3, 4, 6, 2, 2, 7], 10.92, 4),
            ([2, 2, 2], 6, 1),
            ([2, 2, 2], 5.99, 2),
            ([1, 2, 3, 4, 5], 15, 1),
            ([9, 7, 5, 3], 4.5, 7),
            ([22, 8, 15, 18], 3.37, 49),
            ([13, 29, 39, 6, 6, 11], 7.5, 22),
            ([33, 49, 23, 48, 3, 4, 35, 12, 30], 14.04, 25),
        ],
    )
    def test_min_speed_on_time(self, dist: list[int], hour: float, expected: int):
        result = run_min_speed_on_time(Solution, dist, hour)
        assert_min_speed_on_time(result, expected)

    @pytest.mark.parametrize(
        "dist, hour, expected",
        [
            ([1] * 100000, 1000000000, 1),
            ([100000] * 100000, 100000, 100000),
            ([1] * 99999 + [100000], 99999.01, 10000000),
            ([1] * 100000, 99999, -1),
        ],
    )
    def test_min_speed_on_time_near_limits(self, dist: list[int], hour: float, expected: int):
        result = run_min_speed_on_time(Solution, dist, hour)
        assert_min_speed_on_time(result, expected)
