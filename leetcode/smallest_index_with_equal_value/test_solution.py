import pytest

from leetcode_py import logged_test

from .helpers import assert_smallest_equal, run_smallest_equal
from .solution import Solution


class TestSmallestIndexWithEqualValue:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0, 1, 2], 0),
            ([4, 3, 2, 1], 2),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 0], -1),
            ([0], 0),
            ([5], -1),
            ([9, 9], -1),
            ([2, 1], 1),
            ([1, 1, 1], 1),
            ([3, 3, 3, 3], 3),
            ([9, 8, 7, 6, 5, 4, 3, 2, 1, 0], -1),
            ([1, 0, 3, 2, 5, 4, 7, 6, 9, 8], -1),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 9], 9),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 0], 10),
            ([5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], 5),
        ],
    )
    def test_smallest_equal(self, nums: list[int], expected: int):
        result = run_smallest_equal(Solution, nums)
        assert_smallest_equal(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([9] * 9 + [0] * 91, 10),
            ([1] * 100, 1),
            ([(i + 1) % 10 for i in range(100)], -1),
            ([(i + 1) % 10 for i in range(99)] + [9], 99),
        ],
    )
    def test_smallest_equal_near_limits(self, nums: list[int], expected: int):
        result = run_smallest_equal(Solution, nums)
        assert_smallest_equal(result, expected)
