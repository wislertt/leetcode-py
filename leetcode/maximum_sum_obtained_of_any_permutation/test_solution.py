import pytest

from leetcode_py import logged_test

from .helpers import assert_max_sum_range_query, run_max_sum_range_query
from .solution import Solution


class TestMaximumSumObtainedOfAnyPermutation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, requests, expected",
        [
            ([1, 2, 3, 4, 5], [[1, 3], [0, 1]], 19),
            ([1, 2, 3, 4, 5, 6], [[0, 1]], 11),
            ([1, 2, 3, 4, 5, 10], [[0, 2], [1, 3], [1, 1]], 47),
            ([7], [[0, 0]], 7),
            ([0], [[0, 0], [0, 0]], 0),
            ([100000], [[0, 0]], 100000),
            ([0, 0, 0], [[0, 2]], 0),
            ([5, 5, 5, 5], [[0, 1], [2, 3], [1, 2]], 30),
            ([1, 2, 3, 4], [[0, 3]], 10),
            ([9, 8, 7, 6, 5], [[4, 4], [4, 4], [4, 4]], 27),
            ([3, 1, 4, 1, 5, 9, 2], [[0, 6], [2, 4], [3, 3]], 52),
            ([2, 2, 8, 0, 6], [[0, 0], [1, 1], [2, 2]], 16),
            ([10, 20, 30, 40, 50, 60], [[0, 2], [3, 5], [2, 3], [2, 3]], 430),
            ([4, 0, 9, 7, 3, 8, 1], [[1, 5], [0, 2], [2, 6], [2, 2], [5, 6]], 90),
        ],
    )
    def test_max_sum_range_query(self, nums: list[int], requests: list[list[int]], expected: int):
        result = run_max_sum_range_query(Solution, nums, requests)
        assert_max_sum_range_query(result, expected)

    @pytest.mark.parametrize(
        "nums, requests, expected",
        [
            ([100000] * 100000, [[0, 99999]] * 100000, 993000007),
            (list(range(100000)), [[i, i] for i in range(100000)], 999949972),
            ([100000] * 100000, [[i, 99999] for i in range(100000)], 996499972),
        ],
    )
    def test_max_sum_range_query_near_limits(
        self, nums: list[int], requests: list[list[int]], expected: int
    ):
        result = run_max_sum_range_query(Solution, nums, requests)
        assert_max_sum_range_query(result, expected)
