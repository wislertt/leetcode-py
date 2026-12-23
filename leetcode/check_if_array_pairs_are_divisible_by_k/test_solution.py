import pytest

from leetcode_py import logged_test

from .helpers import assert_can_arrange, run_can_arrange
from .solution import Solution


class TestCheckIfArrayPairsAreDivisibleByK:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            ([1, 2, 3, 4, 5, 10, 6, 7, 8, 9], 5, True),
            ([1, 2, 3, 4, 5, 6], 7, True),
            ([1, 2, 3, 4, 5, 6], 10, False),
            ([1, 1], 1, True),
            ([1, 2], 2, False),
            ([-1, 1], 5, True),
            ([-4, -6], 5, True),
            ([-1, -1], 3, False),
            ([0, 0, 0, 0], 7, True),
            ([5, 5, 5, 1], 5, False),
            ([2, 2, 2, 2], 4, True),
            ([2, 2, 2, 4], 4, False),
            ([-10, 10, -3, 3, 7, 13], 10, True),
            ([1, 1, 1, 2, 2, 2], 3, True),
            ([1, 1, 2, 2, 2, 2], 3, False),
            ([1000000000, -1000000000], 100000, True),
        ],
    )
    def test_can_arrange(self, arr: list[int], k: int, expected: bool):
        result = run_can_arrange(Solution, arr, k)
        assert_can_arrange(result, expected)

    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            ([1, 4] * 50000, 5, True),
            ([1] * 100000, 3, False),
            ([10**9] * 100000, 10**5, True),
            ([-(10**9), 10**9] * 50000, 99999, True),
            ([*range(1, 100001)], 100000, False),
            ([*range(-50000, 0), *range(1, 50001)], 100000, True),
        ],
    )
    def test_can_arrange_near_limits(self, arr: list[int], k: int, expected: bool):
        result = run_can_arrange(Solution, arr, k)
        assert_can_arrange(result, expected)
