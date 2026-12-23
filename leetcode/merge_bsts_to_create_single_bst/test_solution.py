import pytest

from leetcode_py import logged_test

from .helpers import assert_can_merge, run_can_merge
from .solution import Solution


class TestMergeBSTsToCreateSingleBST:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "tree_lists, expected_list",
        [
            ([[2, 1], [3, 2, 5], [5, 4]], [3, 2, 5, 1, None, 4]),
            ([[5, 3, 8], [3, 2, 6]], []),
            ([[5, 4], [3]], []),
            ([[1]], [1]),
            ([[50000]], [50000]),
            ([[2, 1, 3]], [2, 1, 3]),
            ([[1], [2]], []),
            ([[2, 1], [1]], [2, 1]),
            ([[1, None, 3], [3, 2]], [1, None, 3, 2]),
            ([[2, 1], [1, None, 2]], []),
            ([[1, None, 2], [2, 1]], []),
            ([[5, 3, 7], [3, 2, 4], [7, 6, 8]], [5, 3, 7, 2, 4, 6, 8]),
            ([[5, 3, 7], [3, 2, 6]], []),
            ([[5, 3], [3, 1, 4], [7, 6]], []),
            ([[4, 2, 6], [2, 1, 3], [6, 5, 7], [9, 8]], []),
            ([[3, 1], [1, None, 2], [2]], [3, 1, None, None, 2]),
            ([[10, 5, 15], [5, None, 12]], []),
            ([[2, 1, 3], [3, 1]], []),
            ([[5, 2], [3, 1, 4], [4, 3]], []),
            (
                [[2, None, 20], [24, None, 27], [18, 15], [20, 18, 24]],
                [2, None, 20, 18, 24, 15, None, None, 27],
            ),
            (
                [[24, 15], [2, None, 11], [15, 2, 19], [11, 6], [25, 24, 27]],
                [25, 24, 27, 15, None, None, None, 2, 19, None, 11, None, None, 6],
            ),
            ([[12, None, 14], [20, 10, 22], [28, 15], [10, 5, 12], [14, None, 18]], []),
            (
                [[17, 16, 22], [23, None, 28], [16, 11], [11, 8], [22, 18, 23]],
                [17, 16, 22, 11, None, 18, 23, 8, None, None, None, None, 28],
            ),
            ([[23, 9], [4, None, 18], [18, None, 23]], []),
            (
                [[22, 19], [18, 7, 22], [26, 18, 29], [7, 1, 17]],
                [26, 18, 29, 7, 22, None, None, 1, 17, 19],
            ),
            ([[4, 1], [6, 4, 7], [9, 6, 28], [28, 25], [7, None, 12]], []),
            ([[10, 7, 24], [18, None, 19], [7, 3], [24, 5, 25], [19, None, 20]], []),
        ],
    )
    def test_can_merge(self, tree_lists: list[list[int | None]], expected_list: list[int | None]):
        result = run_can_merge(Solution, tree_lists)
        assert_can_merge(result, expected_list)

    @pytest.mark.parametrize(
        "tree_lists, expected_list",
        [
            pytest.param(
                [[i, None, i + 1] for i in range(1, 50000)] + [[50000]],
                [x for i in range(1, 50001) for x in (i, None)],
                id="right-chain",
            ),
            pytest.param(
                [[i, i - 1] for i in range(50000, 1, -1)] + [[1]],
                [50000] + [x for i in range(49999, 0, -1) for x in (i, None)],
                id="left-chain",
            ),
            pytest.param(
                [[i, None, i + 1] for i in range(1, 49999)] + [[50000, 49999]], [], id="two-roots"
            ),
            pytest.param([[i] for i in range(1, 50001)], [], id="all-single-nodes"),
        ],
    )
    def test_can_merge_near_limits(
        self, tree_lists: list[list[int | None]], expected_list: list[int | None]
    ):
        result = run_can_merge(Solution, tree_lists)
        assert_can_merge(result, expected_list)
