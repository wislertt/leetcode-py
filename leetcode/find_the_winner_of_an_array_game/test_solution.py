import pytest

from leetcode_py import logged_test

from .helpers import assert_get_winner, run_get_winner
from .solution import Solution


class TestFindTheWinnerOfAnArrayGame:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            ([2, 1, 3, 5, 4, 6, 7], 2, 5),
            ([3, 2, 1], 10, 3),
            ([1, 2], 1, 2),
            ([2, 1], 1, 2),
            ([2, 1], 1000000000, 2),
            ([1, 1000000], 3, 1000000),
            ([1, 2, 3, 4, 5], 1, 2),
            ([1, 2, 3, 4, 5], 2, 5),
            ([5, 4, 3, 2, 1], 3, 5),
            ([1, 25, 35, 42, 68, 70], 1, 25),
            ([4, 1, 2, 6, 3, 5], 2, 4),
            ([9, 1, 8, 2, 10, 3], 3, 9),
            ([40, 69, 7, 32, 24, 47], 4, 69),
            ([47, 1, 37, 91, 46, 29, 44, 43, 75, 63], 3, 91),
            ([5, 30, 28, 82, 15, 32, 26, 14, 74, 95, 92, 96, 86, 11, 94], 2, 30),
        ],
    )
    def test_get_winner(self, arr: list[int], k: int, expected: int):
        result = run_get_winner(Solution, arr, k)
        assert_get_winner(result, expected)

    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            (list(range(1, 100001)), 1_000_000_000, 100000),
            ([*range(2, 100001), 1], 99_998, 100000),
            ([100000, *range(1, 100000)], 1_000_000_000, 100000),
        ],
    )
    def test_get_winner_near_limits(self, arr: list[int], k: int, expected: int):
        result = run_get_winner(Solution, arr, k)
        assert_get_winner(result, expected)
