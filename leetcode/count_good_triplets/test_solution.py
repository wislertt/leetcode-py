import pytest

from leetcode_py import logged_test

from .helpers import assert_count_good_triplets, run_count_good_triplets
from .solution import Solution


class TestCountGoodTriplets:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, a, b, c, expected",
        [
            ([3, 0, 1, 1, 9, 7], 7, 2, 3, 4),
            ([1, 1, 2, 2, 3], 0, 0, 1, 0),
            ([1, 2, 3], 1000, 1000, 1000, 1),
            ([0, 0, 0], 0, 0, 0, 1),
            ([0, 500, 1000], 0, 0, 0, 0),
            ([0, 1000, 0, 1000], 1000, 1000, 0, 2),
            ([1, 2, 3, 4, 5], 1, 1, 2, 3),
            ([5, 4, 3, 2, 1], 2, 2, 4, 8),
            ([7, 7, 7, 7, 7], 0, 0, 0, 10),
            ([10, 1, 10, 1, 10], 0, 9, 9, 3),
            ([2, 4, 1, 2, 3, 4], 2, 2, 2, 13),
            ([6, 3, 1, 0, 1, 5, 3, 4, 2, 5], 9, 2, 8, 76),
            ([9, 2, 10, 5, 11, 20, 15, 10, 19, 19, 15, 5, 9, 2, 18], 14, 8, 2, 54),
            (
                [
                    34,
                    594,
                    44,
                    654,
                    519,
                    178,
                    91,
                    252,
                    173,
                    815,
                    828,
                    57,
                    89,
                    346,
                    153,
                    142,
                    758,
                    734,
                    553,
                    579,
                ],
                779,
                186,
                204,
                157,
            ),
        ],
    )
    def test_count_good_triplets(self, arr: list[int], a: int, b: int, c: int, expected: int):
        result = run_count_good_triplets(Solution, arr, a, b, c)
        assert_count_good_triplets(result, expected)

    @pytest.mark.parametrize(
        "arr, a, b, c, expected",
        [
            ([0] * 100, 0, 0, 0, 161700),
            ([0, 1000] * 50, 1000, 1000, 1000, 161700),
            (list(range(901, 1001)), 2, 2, 2, 98),
        ],
    )
    def test_count_good_triplets_near_limits(
        self, arr: list[int], a: int, b: int, c: int, expected: int
    ):
        result = run_count_good_triplets(Solution, arr, a, b, c)
        assert_count_good_triplets(result, expected)
