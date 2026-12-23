import pytest

from leetcode_py import logged_test

from .helpers import assert_max_depth_bst, run_max_depth_bst
from .solution import Solution


class TestDepthOfBSTGivenInsertionOrder:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "order, expected",
        [
            ([2, 1, 4, 3], 3),
            ([2, 1, 3, 4], 3),
            ([1, 2, 3, 4], 4),
            ([1], 1),
            ([1, 2], 2),
            ([2, 1], 2),
            ([2, 1, 3], 2),
            ([4, 3, 2, 1], 4),
            ([4, 2, 6, 1, 3, 5, 7], 3),
            ([1, 5, 2, 4, 3], 5),
            ([5, 1, 4, 2, 3], 5),
            ([3, 1, 5, 2, 4, 6], 3),
            ([1, 8, 4, 5, 6, 7, 2, 3], 6),
            ([9, 10, 5, 1, 8, 7, 2, 3, 4, 6], 6),
            ([7, 6, 5, 10, 11, 8, 9, 2, 1, 3, 4, 12], 6),
            ([14, 5, 11, 13, 12, 17, 16, 8, 3, 2, 18, 1, 15, 4, 9, 6, 10, 20, 7, 19], 6),
        ],
    )
    def test_max_depth_bst(self, order: list[int], expected: int):
        result = run_max_depth_bst(Solution, order)
        assert_max_depth_bst(result, expected)

    @pytest.mark.parametrize(
        "order, expected",
        [
            (list(range(1, 100001)), 100000),
            (list(range(100000, 0, -1)), 100000),
            ([*range(1, 100001, 2), *range(2, 100001, 2)], 50001),
            ([50000, *range(1, 50000), *range(50001, 100001)], 50001),
        ],
    )
    def test_max_depth_bst_near_limits(self, order: list[int], expected: int):
        result = run_max_depth_bst(Solution, order)
        assert_max_depth_bst(result, expected)
