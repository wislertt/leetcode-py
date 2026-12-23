import pytest

from leetcode_py import logged_test

from .helpers import assert_min_operations, run_min_operations
from .solution import Solution


class TestMinimumOperationsToMakeTheArrayIncreasing:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 1, 1], 3),
            ([1, 5, 2, 4, 1], 14),
            ([8], 0),
            ([1, 2, 3], 0),
            ([3, 2, 1], 6),
            ([1, 1], 1),
            ([2, 1], 2),
            ([1, 10000], 0),
            ([10000, 1], 10000),
            ([5, 5, 5, 5], 6),
            ([1, 3, 3, 3, 7], 3),
            ([10, 1, 1], 21),
            ([18, 7, 17, 10, 11], 37),
            ([1, 15, 13, 20], 3),
            ([6, 4, 11, 20], 3),
            ([10, 11, 5, 17, 10], 15),
        ],
    )
    def test_min_operations(self, nums: list[int], expected: int):
        result = run_min_operations(Solution, nums)
        assert_min_operations(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            pytest.param([10000] * 5000, 12497500, id="all-max"),
            pytest.param([1] * 5000, 12497500, id="all-min"),
            pytest.param(list(range(1, 5001)), 0, id="already-increasing"),
            pytest.param([10000] + [1] * 4999, 62482501, id="max-then-min"),
        ],
    )
    def test_min_operations_near_limits(self, nums: list[int], expected: int):
        result = run_min_operations(Solution, nums)
        assert_min_operations(result, expected)
