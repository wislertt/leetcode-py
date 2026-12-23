import pytest

from leetcode_py import logged_test

from .helpers import assert_can_three_parts_equal_sum, run_can_three_parts_equal_sum
from .solution import Solution


class TestPartitionArrayIntoThreePartsWithEqualSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([0, 2, 1, -6, 6, -7, 9, 1, 2, 0, 1], True),
            ([0, 2, 1, -6, 6, 7, 9, -1, 2, 0, 1], False),
            ([3, 3, 6, 5, -2, 2, 5, 1, -9, 4], True),
            ([0, 0, 0], True),
            ([1, 1, 1], True),
            ([1, 2, 3], False),
            ([1, -1, 0], False),
            ([0, 0, 0, 0], True),
            ([1, -1, 1, -1], False),
            ([1, -1, 1, -1, 1, -1], True),
            ([10000, 10000, 10000], True),
            ([-10000, -10000, -10000], True),
            ([10000, -10000, 10000], False),
            ([18, 12, -18, 18, -12, -6, 12, 18], False),
            ([1, 1, 1, 1], False),
            ([3, 0, 0, 6], False),
            ([6, 1, 1, 13, -1, 0, -10, 20], False),
            ([1, 2, 3, 3], True),
            ([1, 2, 3, -3, -4, 5, 5], True),
            ([-4, 4, -3, 2, 4, 3, -3, 2, 4], True),
            ([1, -3, -5, -3, 1, 2, -2], False),
            ([4, 4, -2, 4, 0, 5, 2, 2, -3, 5, 1, 5], False),
        ],
    )
    def test_can_three_parts_equal_sum(self, arr: list[int], expected: bool):
        result = run_can_three_parts_equal_sum(Solution, arr)
        assert_can_three_parts_equal_sum(result, expected)
