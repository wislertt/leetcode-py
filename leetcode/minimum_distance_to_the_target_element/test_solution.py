import pytest

from leetcode_py import logged_test

from .helpers import assert_get_min_distance, run_get_min_distance
from .solution import Solution


class TestMinimumDistanceToTheTargetElement:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, target, start, expected",
        [
            ([1, 2, 3, 4, 5], 5, 3, 1),
            ([1], 1, 0, 0),
            ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 1, 0, 0),
            ([5, 3, 6], 5, 2, 2),
            ([2, 7], 7, 0, 1),
            ([4, 9, 9, 9, 4], 4, 2, 2),
            ([8, 1, 2, 3], 8, 3, 3),
            ([1, 2, 3, 8], 8, 0, 3),
            ([10000, 1, 10000], 10000, 1, 1),
            ([3, 3, 5, 3, 3], 5, 2, 0),
            ([1, 2, 2, 3, 4, 5, 6], 2, 6, 4),
            ([6, 5, 4, 3, 2, 1], 6, 5, 5),
            ([1, 4, 4, 4, 1, 1, 5, 3, 3, 5, 3, 5], 3, 8, 0),
            ([1, 5, 2, 2, 5, 2, 4], 1, 4, 4),
            ([4, 1, 1, 4, 5, 3, 4, 4, 1, 3, 5], 3, 0, 5),
            ([5, 4, 2, 5, 3, 4, 1, 2, 2, 4], 2, 7, 0),
        ],
    )
    def test_get_min_distance(self, nums: list[int], target: int, start: int, expected: int):
        result = run_get_min_distance(Solution, nums, target, start)
        assert_get_min_distance(result, expected)

    @pytest.mark.parametrize(
        "nums, target, start, expected",
        [
            ([1] * 999 + [2], 2, 0, 999),
            ([2] + [1] * 999, 2, 999, 999),
            ([10000] * 1000, 10000, 500, 0),
        ],
    )
    def test_get_min_distance_near_limits(
        self, nums: list[int], target: int, start: int, expected: int
    ):
        result = run_get_min_distance(Solution, nums, target, start)
        assert_get_min_distance(result, expected)
