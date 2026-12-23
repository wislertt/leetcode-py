import pytest

from leetcode_py import logged_test

from .helpers import assert_find_gcd, run_find_gcd
from .solution import Solution


class TestFindGreatestCommonDivisorOfArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 5, 6, 9, 10], 2),
            ([7, 5, 6, 8, 3], 1),
            ([3, 3], 3),
            ([1, 1], 1),
            ([1, 1000], 1),
            ([1000, 1000], 1000),
            ([500, 1000], 500),
            ([997, 991], 1),
            ([12, 18], 6),
            ([6, 7, 9], 3),
            ([10, 10, 10, 25], 5),
            ([2, 4, 6, 8, 10, 12], 2),
            ([100, 75, 50, 25], 25),
            ([81, 5, 27, 9], 1),
            ([48, 17, 36, 64], 1),
            ([14, 21, 35, 49], 7),
        ],
    )
    def test_find_gcd(self, nums: list[int], expected: int):
        result = run_find_gcd(Solution, nums)
        assert_find_gcd(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [([1000] * 999 + [500], 500), (list(range(1, 1001)), 1), ([2] * 500 + [1000] * 500, 2)],
    )
    def test_find_gcd_near_limits(self, nums: list[int], expected: int):
        result = run_find_gcd(Solution, nums)
        assert_find_gcd(result, expected)
