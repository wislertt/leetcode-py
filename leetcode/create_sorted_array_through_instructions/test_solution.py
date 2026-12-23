import pytest

from leetcode_py import logged_test

from .helpers import assert_create_sorted_array, run_create_sorted_array
from .solution import Solution


class TestCreateSortedArrayThroughInstructions:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "instructions, expected",
        [
            ([1, 5, 6, 2], 1),
            ([1, 2, 3, 6, 5, 4], 3),
            ([1, 3, 3, 3, 2, 4, 2, 1, 2], 4),
            ([1], 0),
            ([100000], 0),
            ([1, 2], 0),
            ([2, 2, 2, 2], 0),
            ([1, 2, 3, 4, 5], 0),
            ([5, 4, 3, 2, 1], 0),
            ([1, 100000, 50000], 1),
            ([1, 9, 2, 8, 3, 7, 4, 6, 5], 16),
            ([3, 1, 3, 1, 2, 2, 3, 1, 2], 7),
            ([5, 4, 3, 2, 5, 5, 5, 1], 0),
            ([6, 4, 20, 7, 15, 5, 6, 13, 3, 15, 2, 8], 12),
            ([5, 8, 5, 3, 6, 6, 3, 4, 6, 2, 3, 1, 4, 8, 4, 1, 5, 7, 2, 7], 27),
        ],
    )
    def test_create_sorted_array(self, instructions: list[int], expected: int):
        result = run_create_sorted_array(Solution, instructions)
        assert_create_sorted_array(result, expected)

    @pytest.mark.parametrize(
        "instructions, expected",
        [
            (list(range(1, 100001)), 0),
            ([100000] * 100000, 0),
            ([x for i in range(1, 50001) for x in (i, 100001 - i)], 499949986),
        ],
    )
    def test_create_sorted_array_near_limits(self, instructions: list[int], expected: int):
        result = run_create_sorted_array(Solution, instructions)
        assert_create_sorted_array(result, expected)
