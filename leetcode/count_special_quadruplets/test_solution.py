import pytest

from leetcode_py import logged_test

from .helpers import assert_count_quadruplets, run_count_quadruplets
from .solution import Solution


class TestCountSpecialQuadruplets:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 2, 3, 6], 1),
            ([3, 3, 6, 4, 5], 0),
            ([1, 1, 1, 3, 5], 4),
            ([1, 1, 1, 3], 1),
            ([1, 1, 1, 4], 0),
            ([3, 1, 1, 1], 0),
            ([1, 2, 3, 4, 5, 6, 7, 8], 4),
            ([8, 7, 6, 5, 4, 3, 2, 1], 0),
            ([2, 2, 2, 6, 6], 2),
            ([33, 33, 34, 100], 1),
            ([100, 100, 100, 100], 0),
            ([10, 20, 30, 60, 1, 2, 3, 6], 2),
            ([4, 2, 1, 4, 4, 3], 0),
            ([3, 3, 6, 2, 2, 4, 5, 5, 2, 4], 0),
            ([4, 6, 7, 8, 4, 7, 5, 5, 5, 8, 5, 5, 3, 2, 5], 0),
            ([10, 9, 7, 2, 11, 12, 3, 9, 5, 8, 5, 6, 3, 9, 8, 12, 12, 3, 4, 5], 9),
        ],
    )
    def test_count_quadruplets(self, nums: list[int], expected: int):
        result = run_count_quadruplets(Solution, nums)
        assert_count_quadruplets(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1] * 50, 0),
            ([1] * 47 + [3] * 3, 48645),
            ([100] * 50, 0),
            (list(range(1, 51)), 2972),
            (list(range(100, 50, -1)), 0),
            ([1] * 25 + [3] * 25, 57500),
        ],
    )
    def test_count_quadruplets_near_limits(self, nums: list[int], expected: int):
        result = run_count_quadruplets(Solution, nums)
        assert_count_quadruplets(result, expected)
