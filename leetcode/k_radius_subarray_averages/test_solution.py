import pytest

from leetcode_py import logged_test

from .helpers import assert_get_averages, run_get_averages
from .solution import Solution


class TestKRadiusSubarrayAverages:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([7, 4, 3, 9, 1, 8, 5, 2, 6], 3, [-1, -1, -1, 5, 4, 4, -1, -1, -1]),
            ([100000], 0, [100000]),
            ([8], 100000, [-1]),
            ([0], 0, [0]),
            ([1, 2, 3, 4, 5], 0, [1, 2, 3, 4, 5]),
            ([1, 2, 3], 1, [-1, 2, -1]),
            ([1, 2], 1, [-1, -1]),
            ([2, 3, 4], 2, [-1, -1, -1]),
            ([5, 5, 5, 5, 5, 5], 2, [-1, -1, 5, 5, -1, -1]),
            ([0, 0, 0, 1], 1, [-1, 0, 0, -1]),
            ([100000, 100000, 100000, 100000, 100000], 2, [-1, -1, 100000, -1, -1]),
            ([9, 8, 7, 6, 5, 4, 3, 2, 1], 4, [-1, -1, -1, -1, 5, -1, -1, -1, -1]),
            ([1, 3, 5, 7, 9, 11, 13], 2, [-1, -1, 5, 7, 9, -1, -1]),
            ([79, 46, 60, 69, 1, 17, 48], 1, [-1, 61, 58, 43, 29, 22, -1]),
            ([25, 63, 89, 93, 69, 70, 41], 1, [-1, 59, 81, 83, 77, 60, -1]),
            (
                [98, 90, 100, 49, 95, 13, 82, 53, 44, 77, 61, 71],
                2,
                [-1, -1, 86, 69, 67, 58, 57, 53, 63, 61, -1, -1],
            ),
            ([67, 4, 80, 70, 90, 4, 9], 2, [-1, -1, 62, 49, 50, -1, -1]),
        ],
    )
    def test_get_averages(self, nums: list[int], k: int, expected: list[int]):
        result = run_get_averages(Solution, nums, k)
        assert_get_averages(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([100000] * 100000, 100000, [-1] * 100000),
            ([100000] * 100000, 49999, [-1] * 49999 + [100000] * 2 + [-1] * 49999),
            (list(range(100000)), 1000, [-1] * 1000 + list(range(1000, 99000)) + [-1] * 1000),
        ],
    )
    def test_get_averages_near_limits(self, nums: list[int], k: int, expected: list[int]):
        result = run_get_averages(Solution, nums, k)
        assert_get_averages(result, expected)
