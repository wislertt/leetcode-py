import pytest

from leetcode_py import logged_test

from .helpers import assert_min_stone_sum, run_min_stone_sum
from .solution import Solution


class TestRemoveStonesToMinimizeTheTotal:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "piles, k, expected",
        [
            ([5, 4, 9], 2, 12),
            ([4, 3, 6, 7], 3, 12),
            ([1], 1, 1),
            ([2], 1, 1),
            ([10000], 1, 5000),
            ([10000], 100000, 1),
            ([1, 1, 1, 1], 5, 4),
            ([7, 7, 7], 3, 12),
            ([1, 2, 3, 4, 5], 3, 10),
            ([9, 8, 7, 6, 5], 4, 21),
            ([100, 1, 1], 4, 9),
            ([3, 3, 3, 3], 10, 4),
            ([7, 21, 49], 3, 31),
            ([47, 5, 7, 12], 3, 30),
            ([44, 25, 42], 4, 45),
            ([23, 23, 39, 16, 34, 53], 7, 81),
            ([36, 57, 4, 8], 5, 29),
        ],
    )
    def test_min_stone_sum(self, piles: list[int], k: int, expected: int):
        result = run_min_stone_sum(Solution, piles, k)
        assert_min_stone_sum(result, expected)

    @pytest.mark.parametrize(
        "piles, k, expected",
        [
            ([10000] * 100000, 100000, 500000000),
            ([1] * 100000, 100000, 100000),
            (list(range(1, 10001)) * 10, 100000, 208383330),
            ([10000] + [1] * 99999, 100000, 100000),
        ],
    )
    def test_min_stone_sum_near_limits(self, piles: list[int], k: int, expected: int):
        result = run_min_stone_sum(Solution, piles, k)
        assert_min_stone_sum(result, expected)
