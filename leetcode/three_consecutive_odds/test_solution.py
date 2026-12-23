import pytest

from leetcode_py import logged_test

from .helpers import assert_three_consecutive_odds, run_three_consecutive_odds
from .solution import Solution


class TestThreeConsecutiveOdds:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([2, 6, 4, 1], False),
            ([1, 2, 34, 3, 4, 5, 7, 23, 12], True),
            ([1], False),
            ([2], False),
            ([1, 3], False),
            ([1, 3, 5], True),
            ([2, 4, 6], False),
            ([1, 3, 2, 5, 7], False),
            ([2, 4, 1, 3, 5], True),
            ([1, 3, 5, 2, 4], True),
            ([1000, 999, 999, 999, 1000], True),
            ([1, 1, 2, 1, 1, 2, 1, 1], False),
            ([1, 2, 3, 4, 5, 6, 7], False),
            ([622, 78, 648, 751, 61, 291], True),
            ([368, 670, 346, 214, 446, 652, 61, 947, 715], True),
            ([305, 35, 78, 783, 293, 582, 462, 907, 465, 922, 199, 23], False),
        ],
    )
    def test_three_consecutive_odds(self, arr: list[int], expected: bool):
        result = run_three_consecutive_odds(Solution, arr)
        assert_three_consecutive_odds(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [([2] * 997 + [1, 3, 5], True), ([1, 3, 2] * 333 + [1], False), ([1000] * 1000, False)],
    )
    def test_three_consecutive_odds_near_limits(self, arr: list[int], expected: bool):
        result = run_three_consecutive_odds(Solution, arr)
        assert_three_consecutive_odds(result, expected)
