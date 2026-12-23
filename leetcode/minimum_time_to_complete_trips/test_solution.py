import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_time, run_minimum_time
from .solution import Solution


class TestMinimumTimeToCompleteTrips:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "time, total_trips, expected",
        [
            ([1, 2, 3], 5, 3),
            ([2], 1, 2),
            ([1], 1, 1),
            ([5], 7, 35),
            ([3, 3, 3], 7, 9),
            ([1, 2, 3, 4, 5], 1, 1),
            ([5, 4, 3, 2, 1], 15, 8),
            ([2, 4, 10], 8, 10),
            ([10, 1], 25, 23),
            ([7, 11, 13], 3, 13),
            ([9, 9], 2, 9),
            ([10000000], 1, 10000000),
            ([1, 10000000], 1000, 1000),
            ([4, 12, 3], 10, 16),
            ([5, 10, 20, 6, 10, 2], 40, 40),
            ([6, 8, 11, 15, 13, 7, 16, 10, 12, 17], 200, 210),
        ],
    )
    def test_minimum_time(self, time: list[int], total_trips: int, expected: int):
        result = run_minimum_time(Solution, time, total_trips)
        assert_minimum_time(result, expected)

    @pytest.mark.parametrize(
        "time, total_trips, expected",
        [([10**7], 10**7, 10**14), ([10**7] * 100000, 10**7, 10**9), ([1] * 100000, 10**7, 100)],
    )
    def test_minimum_time_near_limits(self, time: list[int], total_trips: int, expected: int):
        result = run_minimum_time(Solution, time, total_trips)
        assert_minimum_time(result, expected)
