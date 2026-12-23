import pytest

from leetcode_py import logged_test

from .helpers import assert_max_operations, run_max_operations
from .solution import Solution


class TestMaxNumberOfKSumPairs:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 2, 3, 4], 5, 2),
            ([3, 1, 3, 4, 3], 6, 1),
            ([1], 2, 0),
            ([1, 1], 2, 1),
            ([1, 1, 1], 2, 1),
            ([3, 3, 3, 3], 6, 2),
            ([2, 2, 2], 5, 0),
            ([5, 6, 7], 1, 0),
            ([1, 2, 3, 4, 5, 6], 7, 3),
            ([4, 4, 1, 3, 1, 3], 4, 2),
            ([2, 5, 4, 4, 1, 3, 4, 4, 1, 4, 4, 1, 2, 1, 2, 2, 3, 2, 4, 2], 3, 4),
            ([1000000000, 1], 1000000000, 0),
            ([500000000, 500000000], 1000000000, 1),
            ([999999999, 1, 1000000000], 1000000000, 1),
            ([1, 6, 2, 3, 4, 1, 2, 3], 7, 2),
            ([5, 5, 1, 8, 8, 4, 1, 3, 2, 8, 2, 5, 7, 8, 1], 9, 5),
        ],
    )
    def test_max_operations(self, nums: list[int], k: int, expected: int):
        result = run_max_operations(Solution, nums, k)
        assert_max_operations(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1] * 100000, 2, 50000),
            ([10**9] * 100000, 10**9, 0),
            (list(range(1, 100001)), 100001, 50000),
        ],
    )
    def test_max_operations_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_max_operations(Solution, nums, k)
        assert_max_operations(result, expected)
