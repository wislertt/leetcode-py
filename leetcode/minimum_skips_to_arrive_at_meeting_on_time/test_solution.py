import pytest

from leetcode_py import logged_test

from .helpers import assert_min_skips, run_min_skips
from .solution import Solution


class TestMinimumSkipsToArriveAtMeetingOnTime:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "dist, speed, hours_before, expected",
        [
            ([1, 3, 2], 4, 2, 1),
            ([7, 3, 5, 5], 2, 10, 2),
            ([7, 3, 5, 5], 1, 10, -1),
            ([1], 1, 1, 0),
            ([2], 1, 1, -1),
            ([5], 5, 1, 0),
            ([6], 5, 1, -1),
            ([1, 1], 2, 1, 1),
            ([1, 1], 1000000, 1, 1),
            ([3, 3, 3], 3, 3, 0),
            ([3, 3, 3], 3, 2, -1),
            ([1, 1, 1, 1], 3, 2, 2),
            ([1, 2, 3, 4, 5], 4, 4, 3),
            ([5, 4, 3, 2, 1], 4, 4, 3),
            ([100000, 100000], 1, 200000, 0),
            ([100000, 100000], 1, 199999, -1),
            ([19, 13, 7, 18, 11, 17, 17, 11], 3, 38, 4),
            ([12, 10, 10, 17], 11, 5, 1),
            ([13, 1, 2, 7, 19], 5, 10, 1),
            ([15, 11, 3, 5, 15], 2, 26, 1),
            ([1, 11, 19, 16, 13, 16, 15, 6, 11], 8, 15, 2),
            ([13, 16, 9, 1, 20, 13, 14], 7, 13, 2),
        ],
    )
    def test_min_skips(self, dist: list[int], speed: int, hours_before: int, expected: int):
        result = run_min_skips(Solution, dist, speed, hours_before)
        assert_min_skips(result, expected)

    @pytest.mark.parametrize(
        "dist, speed, hours_before, expected",
        [
            ([1] * 1000, 1, 1000, 0),
            ([1] * 1000, 1, 999, -1),
            ([100000] * 1000, 1000000, 100, 900),
            ([100000] * 1000, 1, 10000000, -1),
            ([1] * 1000, 1000000, 1, 999),
            ([99999] * 1000, 100000, 1000, 0),
        ],
    )
    def test_min_skips_near_limits(
        self, dist: list[int], speed: int, hours_before: int, expected: int
    ):
        result = run_min_skips(Solution, dist, speed, hours_before)
        assert_min_skips(result, expected)
