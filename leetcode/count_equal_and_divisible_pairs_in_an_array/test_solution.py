import pytest

from leetcode_py import logged_test

from .helpers import assert_count_pairs, run_count_pairs
from .solution import Solution


class TestCountEqualAndDivisiblePairsInAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([3, 1, 2, 2, 2, 1, 3], 2, 4),
            ([1, 2, 3, 4], 1, 0),
            ([1], 1, 0),
            ([5, 5], 1, 1),
            ([5, 5], 100, 1),
            ([1, 7, 7], 3, 0),
            ([2, 2, 2, 2], 1, 6),
            ([2, 2, 2, 2], 7, 3),
            ([1, 2, 1, 2, 1, 2], 2, 3),
            ([1, 1, 2, 2, 3, 3], 5, 2),
            ([100, 100, 100], 100, 2),
            ([4, 4, 4, 4, 4, 4, 4], 6, 13),
            ([9, 3, 9, 3, 9, 3, 9, 3, 9], 4, 10),
            ([3, 1, 1, 2, 3, 3, 2], 11, 2),
            ([2, 2, 1, 1, 3, 2, 1, 3], 2, 6),
            ([3, 3, 1, 1, 3, 1, 1, 3, 2, 1, 2, 2], 4, 8),
            ([1, 2, 1, 3, 2, 1, 3, 3, 2, 3, 3], 6, 8),
            ([2, 2, 1, 1, 2, 1, 1, 3, 2], 2, 11),
        ],
    )
    def test_count_pairs(self, nums: list[int], k: int, expected: int):
        result = run_count_pairs(Solution, nums, k)
        assert_count_pairs(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([100] * 100, 1, 4950),
            ([1] * 100, 100, 255),
            ([1] * 100, 97, 197),
            (list(range(1, 101)), 1, 0),
        ],
    )
    def test_count_pairs_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_count_pairs(Solution, nums, k)
        assert_count_pairs(result, expected)
