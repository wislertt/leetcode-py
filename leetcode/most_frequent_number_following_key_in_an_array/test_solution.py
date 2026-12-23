import pytest

from leetcode_py import logged_test

from .helpers import assert_most_frequent, run_most_frequent
from .solution import Solution


class TestMostFrequentNumberFollowingKeyInAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, key, expected",
        [
            ([1, 100, 200, 1, 100], 1, 100),
            ([2, 2, 2, 2, 3], 2, 2),
            ([5, 7], 5, 7),
            ([9, 9], 9, 9),
            ([1, 1000, 1000], 1000, 1000),
            ([1000, 1, 1000, 1, 1000], 1000, 1),
            ([3, 4, 3, 5, 3, 5], 3, 5),
            ([1, 2, 3, 4, 5], 4, 5),
            ([8, 6, 8, 6, 8, 7, 7, 7], 8, 6),
            ([4, 1, 4, 2, 4, 2, 4], 4, 2),
            ([2, 3, 2, 3, 1, 1, 1, 1], 2, 3),
            ([3, 1, 2, 1, 4, 4, 4, 4, 2, 3], 3, 1),
            ([4, 2, 1, 4, 4, 1, 1, 3, 2, 2, 1, 3], 2, 1),
            ([4, 1, 2, 4, 2, 3, 2], 1, 2),
            ([4, 1, 1, 3, 1, 4, 4, 3, 2, 2, 3, 2], 3, 2),
        ],
    )
    def test_most_frequent(self, nums: list[int], key: int, expected: int):
        result = run_most_frequent(Solution, nums, key)
        assert_most_frequent(result, expected)

    @pytest.mark.parametrize(
        "nums, key, expected",
        [
            ([1, 2] * 500, 1, 2),
            ([1000] * 1000, 1000, 1000),
            (list(range(1, 1001)), 999, 1000),
            ([7, 3] * 499 + [7, 4], 7, 3),
        ],
    )
    def test_most_frequent_near_limits(self, nums: list[int], key: int, expected: int):
        result = run_most_frequent(Solution, nums, key)
        assert_most_frequent(result, expected)
