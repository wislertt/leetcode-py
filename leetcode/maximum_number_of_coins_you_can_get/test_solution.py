import pytest

from leetcode_py import logged_test

from .helpers import assert_max_coins, run_max_coins
from .solution import Solution


class TestMaximumNumberOfCoinsYouCanGet:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "piles, expected",
        [
            ([2, 4, 1, 2, 7, 8], 9),
            ([2, 4, 5], 4),
            ([9, 8, 7, 6, 5, 1, 2, 3, 4], 18),
            ([1, 1, 1], 1),
            ([10000, 10000, 10000], 10000),
            ([1, 10000, 10000], 10000),
            ([1, 1, 10000], 1),
            ([5, 5, 5, 5, 5, 5], 10),
            ([1, 2, 3, 4, 5, 6], 8),
            ([6, 5, 4, 3, 2, 1], 8),
            ([100, 100, 1, 1, 1, 1], 101),
            ([8, 13, 2, 12, 15, 10], 23),
            ([19, 14, 14, 17, 18, 20, 12, 3, 16], 50),
            ([18, 2, 4, 11, 17, 4, 14, 7, 20], 39),
        ],
    )
    def test_max_coins(self, piles: list[int], expected: int):
        result = run_max_coins(Solution, piles)
        assert_max_coins(result, expected)

    @pytest.mark.parametrize(
        "piles, expected",
        [
            ([10000] * 99999, 333330000),
            ([1] * 66666 + [10000] * 33333, 166676667),
            (list(range(1, 10000)) * 10, 222194445),
        ],
    )
    def test_max_coins_near_limits(self, piles: list[int], expected: int):
        result = run_max_coins(Solution, piles)
        assert_max_coins(result, expected)
