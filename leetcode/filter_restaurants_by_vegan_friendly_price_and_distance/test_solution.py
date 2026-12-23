import pytest

from leetcode_py import logged_test

from .helpers import assert_filter_restaurants, run_filter_restaurants
from .solution import Solution


class TestFilterRestaurantsByVeganFriendlyPriceAndDistance:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "restaurants, vegan_friendly, max_price, max_distance, expected",
        [
            (
                [
                    [1, 4, 1, 40, 10],
                    [2, 8, 0, 50, 5],
                    [3, 8, 1, 30, 4],
                    [4, 10, 0, 10, 3],
                    [5, 1, 1, 15, 1],
                ],
                1,
                50,
                10,
                [3, 1, 5],
            ),
            (
                [
                    [1, 4, 1, 40, 10],
                    [2, 8, 0, 50, 5],
                    [3, 8, 1, 30, 4],
                    [4, 10, 0, 10, 3],
                    [5, 1, 1, 15, 1],
                ],
                0,
                50,
                10,
                [4, 3, 2, 1, 5],
            ),
            (
                [
                    [1, 4, 1, 40, 10],
                    [2, 8, 0, 50, 5],
                    [3, 8, 1, 30, 4],
                    [4, 10, 0, 10, 3],
                    [5, 1, 1, 15, 1],
                ],
                0,
                30,
                3,
                [4, 5],
            ),
            ([[1, 1, 1, 1, 1]], 1, 1, 1, [1]),
            ([[1, 1, 0, 1, 1]], 1, 1, 1, []),
            ([[7, 3, 0, 2, 1]], 0, 1, 1, []),
            ([[7, 3, 1, 1, 2]], 0, 1, 1, []),
            ([[100000, 100000, 1, 100000, 100000]], 1, 100000, 100000, [100000]),
            ([[1, 5, 1, 10, 10], [2, 5, 1, 10, 10], [3, 5, 1, 10, 10]], 1, 10, 10, [3, 2, 1]),
            ([[3, 9, 1, 5, 5], [2, 8, 1, 5, 5], [1, 7, 1, 5, 5]], 0, 5, 5, [3, 2, 1]),
            ([[1, 2, 0, 5, 5], [2, 3, 0, 6, 6]], 1, 100, 100, []),
            (
                [[32, 2, 1, 9, 18], [23, 1, 0, 13, 13], [41, 2, 1, 11, 15], [6, 4, 0, 3, 13]],
                1,
                17,
                15,
                [41],
            ),
            (
                [
                    [5, 4, 0, 12, 3],
                    [8, 2, 1, 12, 9],
                    [14, 3, 1, 1, 11],
                    [1, 4, 1, 7, 19],
                    [28, 2, 0, 12, 8],
                    [33, 2, 0, 17, 8],
                ],
                1,
                9,
                12,
                [14],
            ),
            (
                [
                    [14, 3, 1, 12, 9],
                    [39, 1, 0, 14, 9],
                    [4, 1, 1, 2, 8],
                    [22, 3, 1, 3, 16],
                    [31, 4, 1, 2, 6],
                    [38, 4, 0, 3, 16],
                    [5, 2, 0, 13, 16],
                    [17, 4, 1, 10, 7],
                ],
                0,
                8,
                17,
                [38, 31, 22, 4],
            ),
            (
                [
                    [46, 4, 1, 14, 14],
                    [19, 2, 1, 15, 15],
                    [7, 1, 0, 16, 12],
                    [14, 2, 0, 2, 5],
                    [41, 3, 1, 4, 19],
                    [15, 3, 1, 9, 13],
                    [26, 2, 0, 2, 8],
                    [18, 1, 1, 1, 16],
                    [39, 1, 1, 6, 5],
                    [49, 3, 1, 16, 13],
                ],
                0,
                9,
                19,
                [41, 15, 26, 14, 39, 18],
            ),
        ],
    )
    def test_filter_restaurants(
        self,
        restaurants: list[list[int]],
        vegan_friendly: int,
        max_price: int,
        max_distance: int,
        expected: list[int],
    ):
        result = run_filter_restaurants(
            Solution, restaurants, vegan_friendly, max_price, max_distance
        )
        assert_filter_restaurants(result, expected)

    @pytest.mark.parametrize(
        "restaurants, vegan_friendly, max_price, max_distance, expected",
        [
            ([[i, 1, 1, 1, 1] for i in range(1, 10001)], 1, 1, 1, list(range(10000, 0, -1))),
            ([[i, i, 0, 100000, 100000] for i in range(1, 10001)], 1, 100000, 100000, []),
        ],
    )
    def test_filter_restaurants_near_limits(
        self,
        restaurants: list[list[int]],
        vegan_friendly: int,
        max_price: int,
        max_distance: int,
        expected: list[int],
    ):
        result = run_filter_restaurants(
            Solution, restaurants, vegan_friendly, max_price, max_distance
        )
        assert_filter_restaurants(result, expected)
