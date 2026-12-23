import pytest

from leetcode_py import logged_test

from .helpers import assert_bst_from_preorder, run_bst_from_preorder
from .solution import Solution


class TestConstructBinarySearchTreeFromPreorderTraversal:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "preorder, expected_list",
        [
            ([8, 5, 1, 7, 10, 12], [8, 5, 10, 1, 7, None, 12]),
            ([1, 3], [1, None, 3]),
            ([1], [1]),
            ([1000], [1000]),
            ([3, 1], [3, 1]),
            ([1, 1000], [1, None, 1000]),
            ([2, 1, 3], [2, 1, 3]),
            ([1, 2, 3, 4, 5], [1, None, 2, None, 3, None, 4, None, 5]),
            ([5, 4, 3, 2, 1], [5, 4, None, 3, None, 2, None, 1]),
            ([1, 5, 2, 4, 3], [1, None, 5, 2, None, None, 4, 3]),
            ([5, 1, 4, 2, 3], [5, 1, None, None, 4, 2, None, None, 3]),
            ([4, 2, 1, 3, 6, 5, 7], [4, 2, 6, 1, 3, 5, 7]),
            ([10, 5, 1, 7, 40, 50], [10, 5, 40, 1, 7, None, 50]),
            ([50, 30, 20, 40, 70, 60, 80], [50, 30, 70, 20, 40, 60, 80]),
            ([6, 22, 34, 29, 50, 46], [6, None, 22, None, 34, 29, 50, None, None, 46]),
            ([50, 29, 22, 20, 9, 24, 30], [50, 29, None, 22, 30, 20, 24, None, None, 9]),
            ([41, 24, 4, 14, 39, 36, 43, 53], [41, 24, 43, 4, 39, None, 53, None, 14, 36]),
        ],
    )
    def test_bst_from_preorder(self, preorder: list[int], expected_list: list[int | None]):
        result = run_bst_from_preorder(Solution, preorder)
        assert_bst_from_preorder(result, expected_list)
