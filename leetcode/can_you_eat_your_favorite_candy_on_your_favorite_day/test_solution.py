import pytest

from leetcode_py import logged_test

from .helpers import assert_can_eat, run_can_eat
from .solution import Solution


class TestCanYouEatYourFavoriteCandyOnYourFavoriteDay:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "candies_count, queries, expected",
        [
            ([7, 4, 5, 3, 8], [[0, 2, 2], [4, 2, 4], [2, 13, 1000000000]], [True, False, True]),
            (
                [5, 2, 6, 4, 1],
                [[3, 1, 2], [4, 10, 3], [3, 10, 100], [4, 100, 30], [1, 3, 1]],
                [False, True, True, False, False],
            ),
            ([1], [[0, 0, 1], [0, 1, 1]], [True, False]),
            ([5], [[0, 4, 1], [0, 5, 1], [0, 0, 1000000000]], [True, False, True]),
            ([3, 3], [[1, 0, 3], [1, 0, 4], [1, 5, 1], [1, 6, 1]], [False, True, True, False]),
            ([3, 3], [[0, 2, 1], [0, 3, 1], [1, 2, 1], [1, 3, 1]], [True, False, False, True]),
            ([4, 4, 4], [[2, 1, 4], [2, 1, 5], [0, 3, 1], [0, 4, 1]], [False, True, True, False]),
            (
                [1, 1, 1, 1],
                [[3, 0, 3], [3, 0, 4], [3, 3, 1], [3, 4, 1]],
                [False, True, True, False],
            ),
            (
                [2, 4, 6, 8, 10],
                [[4, 1, 10], [4, 1, 11], [2, 11, 1], [2, 12, 1]],
                [False, True, True, False],
            ),
            (
                [100, 1, 100],
                [[1, 100, 1], [1, 101, 1], [1, 1, 50], [1, 1, 51]],
                [True, False, False, True],
            ),
            (
                [8, 4, 4, 5],
                [[1, 20, 3], [2, 19, 2], [2, 15, 5], [1, 13, 2], [0, 3, 8], [1, 8, 2]],
                [False, False, True, False, True, True],
            ),
            (
                [2, 6, 2, 6],
                [[0, 2, 1], [0, 15, 4], [1, 1, 4], [0, 12, 6], [1, 14, 1]],
                [False, False, True, False, False],
            ),
            (
                [7, 1, 2, 1, 6],
                [[1, 5, 1], [2, 5, 6], [4, 2, 8], [4, 3, 8], [3, 17, 3]],
                [False, True, True, True, False],
            ),
        ],
    )
    def test_can_eat(
        self, candies_count: list[int], queries: list[list[int]], expected: list[bool]
    ):
        result = run_can_eat(Solution, candies_count, queries)
        assert_can_eat(result, expected)

    @pytest.mark.parametrize(
        "candies_count, queries, expected",
        [
            (
                [100000] * 100000,
                [[99999, 10**9, 1], [99999, 10**9, 10**9], [0, 0, 1], [99999, 0, 10**9]] * 25000,
                [False, True, True, False] * 25000,
            ),
            (
                [1] * 100000,
                [[99999, 99999, 1], [99999, 0, 99999], [99999, 0, 100000], [0, 1, 1]] * 25000,
                [True, False, True, False] * 25000,
            ),
        ],
    )
    def test_can_eat_near_limits(
        self, candies_count: list[int], queries: list[list[int]], expected: list[bool]
    ):
        result = run_can_eat(Solution, candies_count, queries)
        assert_can_eat(result, expected)
