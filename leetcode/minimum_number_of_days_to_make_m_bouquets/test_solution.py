import pytest

from leetcode_py import logged_test

from .helpers import assert_min_days, run_min_days
from .solution import Solution


class TestMinimumNumberOfDaysToMakeMBouquets:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "bloom_day, m, k, expected",
        [
            ([1, 10, 3, 10, 2], 3, 1, 3),
            ([1, 10, 3, 10, 2], 3, 2, -1),
            ([7, 7, 7, 7, 12, 7, 7], 2, 3, 12),
            ([5], 1, 1, 5),
            ([5], 2, 1, -1),
            ([1000000000, 1000000000], 1, 1, 1000000000),
            ([1000000000, 1000000000], 1, 2, 1000000000),
            ([1, 2, 3, 4, 5], 1, 5, 5),
            ([5, 4, 3, 2, 1], 2, 2, 4),
            ([4, 4, 4, 4], 4, 1, 4),
            ([1, 10, 2, 9, 3, 8, 4, 7, 5, 6], 4, 2, 9),
            ([1, 2, 4, 9, 3, 4, 1], 2, 2, 4),
            ([3, 1, 4], 1000000, 1, -1),
            ([13, 4, 6, 8, 13, 15], 3, 3, -1),
            ([9, 12, 1, 3, 19, 11, 19], 1, 1, 1),
            ([17, 16, 15, 14, 17, 1, 9, 3, 3, 6, 19], 3, 2, 15),
            ([5, 14, 1, 11, 5, 16, 16, 13], 1, 2, 11),
        ],
    )
    def test_min_days(self, bloom_day: list[int], m: int, k: int, expected: int):
        result = run_min_days(Solution, bloom_day, m, k)
        assert_min_days(result, expected)

    @pytest.mark.parametrize(
        "bloom_day, m, k, expected",
        [
            ([1] * 100000, 100000, 1, 1),
            ([10**9] * 100000, 1, 100000, 10**9),
            (list(range(1, 100001)), 50000, 2, 100000),
            ([1] * 100000, 10**6, 1, -1),
        ],
    )
    def test_min_days_near_limits(self, bloom_day: list[int], m: int, k: int, expected: int):
        result = run_min_days(Solution, bloom_day, m, k)
        assert_min_days(result, expected)
