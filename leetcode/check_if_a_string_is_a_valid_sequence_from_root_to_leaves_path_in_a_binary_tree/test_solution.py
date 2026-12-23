import pytest

from leetcode_py import logged_test

from .helpers import assert_is_valid_sequence, run_is_valid_sequence
from .solution import Solution


class TestCheckIfAStringIsAValidSequenceFromRootToLeavesPathInABinaryTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, arr, expected",
        [
            ([0, 1, 0, 0, 1, 0, None, None, 1, 0, 0], [0, 1, 0, 1], True),
            ([0, 1, 0, 0, 1, 0, None, None, 1, 0, 0], [0, 0, 1], False),
            ([0, 1, 0, 0, 1, 0, None, None, 1, 0, 0], [0, 1, 1], False),
            ([0, 1, 0, 0, 1, 0, None, None, 1, 0, 0], [0, 1, 1, 0], True),
            ([0, 1, 0, 0, 1, 0, None, None, 1, 0, 0], [0, 0, 0], True),
            ([0, 1, 0, 0, 1, 0, None, None, 1, 0, 0], [0, 1, 0, 1, 0], False),
            ([], [0], False),
            ([5], [5], True),
            ([5], [4], False),
            ([5], [5, 5], False),
            ([1, 2], [1], False),
            ([1, 2], [1, 2], True),
            ([1, None, 2], [1, 2], True),
            ([1, 1, 1, 2, None, None, 3], [1, 1, 3], True),
            ([1, 1, 1, 2, None, None, 3], [1, 1, 1], False),
            ([9, 8, 7, 6, 5, 4, 3], [9, 7, 3], True),
            ([9, 8, 7, 6, 5, 4, 3], [9, 8, 4], False),
        ],
    )
    def test_is_valid_sequence(self, root_list: list[int | None], arr: list[int], expected: bool):
        result = run_is_valid_sequence(Solution, root_list, arr)
        assert_is_valid_sequence(result, expected)

    @pytest.mark.parametrize(
        "root_list, arr, expected",
        [
            ([1, None] * 5000, [1] * 5000, True),
            ([1, None] * 5000, [1] * 4999, False),
            ([1, None] * 5000, [1] * 4999 + [2], False),
        ],
    )
    def test_is_valid_sequence_near_limits(
        self, root_list: list[int | None], arr: list[int], expected: bool
    ):
        result = run_is_valid_sequence(Solution, root_list, arr)
        assert_is_valid_sequence(result, expected)
