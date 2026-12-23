import pytest

from leetcode_py import logged_test

from .helpers import assert_most_competitive, run_most_competitive
from .solution import Solution


class TestFindTheMostCompetitiveSubsequence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([3, 5, 2, 6], 2, [2, 6]),
            ([2, 4, 3, 3, 5, 4, 9, 6], 4, [2, 3, 3, 4]),
            ([7], 1, [7]),
            ([0, 0, 0, 0], 2, [0, 0]),
            ([1, 2, 3, 4, 5], 3, [1, 2, 3]),
            ([5, 4, 3, 2, 1], 3, [3, 2, 1]),
            ([4, 1, 3, 2], 4, [4, 1, 3, 2]),
            ([9, 8, 7, 1], 1, [1]),
            ([1000000000, 0, 1000000000], 2, [0, 1000000000]),
            ([2, 1, 2, 1, 2, 1], 3, [1, 1, 1]),
            ([3, 3, 1, 3, 3], 3, [1, 3, 3]),
            ([71, 18, 52, 29, 55, 73, 24, 42, 66, 8, 80, 2], 3, [8, 80, 2]),
            ([1, 5, 2, 6, 2, 2, 7, 6, 8, 9], 3, [1, 2, 2]),
            ([4, 3, 8, 2, 1, 2, 4, 4, 2, 3, 6, 0], 3, [1, 2, 0]),
            ([7, 7, 2, 2, 0, 8, 1, 1, 4, 5], 2, [0, 1]),
            ([4, 7, 6, 4, 3, 5, 1, 0, 9, 5, 6, 9], 3, [0, 5, 6]),
        ],
    )
    def test_most_competitive(self, nums: list[int], k: int, expected: list[int]):
        result = run_most_competitive(Solution, nums, k)
        assert_most_competitive(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            (list(range(100000)), 50000, list(range(50000))),
            (list(range(100000, 0, -1)), 3, [3, 2, 1]),
            ([10**9] * 99999 + [0], 2, [10**9, 0]),
            ([5] * 100000, 100000, [5] * 100000),
        ],
    )
    def test_most_competitive_near_limits(self, nums: list[int], k: int, expected: list[int]):
        result = run_most_competitive(Solution, nums, k)
        assert_most_competitive(result, expected)
