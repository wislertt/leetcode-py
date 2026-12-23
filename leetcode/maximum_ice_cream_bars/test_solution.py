import pytest

from leetcode_py import logged_test

from .helpers import assert_max_ice_cream, run_max_ice_cream
from .solution import Solution


class TestMaximumIceCreamBars:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "costs, coins, expected",
        [
            ([1, 3, 2, 4, 1], 7, 4),
            ([10, 6, 8, 7, 7, 8], 5, 0),
            ([1, 6, 3, 1, 2, 5], 20, 6),
            ([1], 1, 1),
            ([2], 1, 0),
            ([1], 100000000, 1),
            ([100000], 100000, 1),
            ([100000], 99999, 0),
            ([3, 3, 3, 3], 9, 3),
            ([3, 3, 3, 3], 8, 2),
            ([1, 2, 3, 4, 5], 15, 5),
            ([1, 2, 3, 4, 5], 14, 4),
            ([5, 4, 3, 2, 1], 6, 3),
            ([10, 5, 10, 5, 3, 7, 7, 9], 30, 5),
            ([1, 33, 4, 33, 19, 22, 35, 7, 31, 16, 8, 29], 210, 11),
        ],
    )
    def test_max_ice_cream(self, costs: list[int], coins: int, expected: int):
        result = run_max_ice_cream(Solution, costs, coins)
        assert_max_ice_cream(result, expected)

    @pytest.mark.parametrize(
        "costs, coins, expected",
        [
            pytest.param([1] * 100000, 10**8, 100000, id="all-ones"),
            pytest.param([100000] * 100000, 10**8, 1000, id="all-max"),
            pytest.param(list(range(100000, 0, -1)), 10**8, 14141, id="distinct-reversed"),
        ],
    )
    def test_max_ice_cream_near_limits(self, costs: list[int], coins: int, expected: int):
        result = run_max_ice_cream(Solution, costs, coins)
        assert_max_ice_cream(result, expected)
