import pytest

from leetcode_py import logged_test

from .helpers import assert_share_candies, run_share_candies
from .solution import Solution


class TestNumberOfUniqueFlavorsAfterSharingKCandies:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "candies, k, expected",
        [
            ([1, 2, 2, 3, 4, 3], 3, 3),
            ([2, 2, 2, 2, 3, 3], 2, 2),
            ([2, 4, 5], 0, 3),
            ([], 0, 0),
            ([7], 0, 1),
            ([7], 1, 0),
            ([1, 2, 3, 4, 5], 5, 0),
            ([1, 2, 3, 4, 5], 2, 3),
            ([9, 9, 9, 9], 2, 1),
            ([1, 1, 2, 2, 3, 3], 2, 3),
            ([1, 2, 1, 2, 1, 2], 3, 2),
            ([5, 6, 7, 5, 6, 7], 3, 3),
            ([1, 2, 3, 3, 3, 3], 3, 3),
            ([3, 3, 3, 1, 2], 3, 2),
            ([100000, 1, 100000, 2], 1, 3),
            ([6, 2, 6, 6, 5], 3, 2),
            ([6, 5, 5, 5, 1, 1, 1, 3, 1, 2, 3], 10, 1),
            ([1, 4, 2, 1, 5, 6, 1, 4, 1, 2, 2, 1, 3], 3, 6),
            ([1, 1, 2, 4, 4, 2, 5, 5, 5, 3, 1, 5, 3], 10, 3),
            ([6, 4, 5, 5, 3], 4, 1),
            ([6, 2, 1, 3, 5], 1, 4),
        ],
    )
    def test_share_candies(self, candies: list[int], k: int, expected: int):
        result = run_share_candies(Solution, candies, k)
        assert_share_candies(result, expected)

    @pytest.mark.parametrize(
        "candies, k, expected",
        [
            (list(range(1, 100001)), 0, 100000),
            (list(range(1, 100001)), 50000, 50000),
            (list(range(1, 100001)), 100000, 0),
            ([100000] * 100000, 1, 1),
            ([1, 2] * 50000, 99998, 2),
        ],
    )
    def test_share_candies_near_limits(self, candies: list[int], k: int, expected: int):
        result = run_share_candies(Solution, candies, k)
        assert_share_candies(result, expected)
