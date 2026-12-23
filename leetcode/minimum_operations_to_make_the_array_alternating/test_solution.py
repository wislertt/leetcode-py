import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_operations, run_minimum_operations
from .solution import Solution


class TestMinimumOperationsToMakeTheArrayAlternating:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([3, 1, 3, 2, 4, 3], 3),
            ([1, 2, 2, 2, 2], 2),
            ([1], 0),
            ([100000], 0),
            ([1, 1], 1),
            ([1, 2], 0),
            ([1, 2, 1, 2, 1, 2], 0),
            ([7, 7, 7, 7, 7, 7, 7], 3),
            ([1, 2, 3, 4, 5], 3),
            ([2, 2, 2, 2, 3, 2], 2),
            ([1, 1, 1, 1, 2, 3], 3),
            ([5, 5, 5, 6, 6, 6], 2),
            ([4, 4, 4, 9, 9, 4, 8, 4], 4),
            ([3, 1, 4, 1, 3, 1, 3, 1, 1], 2),
            ([4, 2, 3, 3, 1, 1, 2, 1, 2, 4, 2], 6),
            ([3, 3, 3, 2, 2, 2, 1, 1, 2, 1, 2], 6),
            ([3, 2, 4], 1),
            ([1, 4, 2, 4, 4, 4, 3, 2, 3, 2, 4], 6),
            ([2, 4, 4, 3, 2, 3, 1, 2], 4),
        ],
    )
    def test_minimum_operations(self, nums: list[int], expected: int):
        result = run_minimum_operations(Solution, nums)
        assert_minimum_operations(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            pytest.param([1] * 100000, 50000, id="all-same"),
            pytest.param([1, 2] * 50000, 0, id="already-alternating"),
            pytest.param(list(range(1, 100001)), 99998, id="all-distinct"),
            pytest.param([1] * 50000 + [2] * 50000, 50000, id="two-halves"),
        ],
    )
    def test_minimum_operations_near_limits(self, nums: list[int], expected: int):
        result = run_minimum_operations(Solution, nums)
        assert_minimum_operations(result, expected)
