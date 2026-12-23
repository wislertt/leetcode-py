import pytest

from leetcode_py import logged_test

from .helpers import assert_lowest_common_ancestor, run_lowest_common_ancestor
from .solution import Solution


class TestLowestCommonAncestorOfABinaryTreeIV:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, node_vals, expected_val",
        [
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [4, 7], 2),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [1], 1),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [7, 6, 2, 4], 5),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [5, 1], 3),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [5, 4], 5),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [0, 8], 1),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [6, 4, 8], 3),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [3, 5, 1, 6, 2, 0, 8, 7, 4], 3),
            ([1], [1], 1),
            ([1, 2], [2, 1], 1),
            ([1, None, 2, None, 3], [3, 2], 2),
            ([4, 2, 6, 1, 3, 5, 7], [1, 3], 2),
            ([4, 2, 6, 1, 3, 5, 7], [7, 5, 6], 6),
            ([4, 2, 6, 1, 3, 5, 7], [1, 3, 5, 7], 4),
            ([-1000000000, 1000000000, 0], [1000000000, 0], -1000000000),
            ([-93, -86, -40, -33, 83, -13, 14, 70, 84, 93, 11, 43], [93, -93, 84], -93),
            (
                [
                    -89,
                    61,
                    -19,
                    98,
                    65,
                    -72,
                    97,
                    50,
                    -30,
                    52,
                    -82,
                    1,
                    28,
                    -51,
                    53,
                    23,
                    40,
                    -26,
                    25,
                    64,
                ],
                [-19, 25, -26],
                -89,
            ),
        ],
    )
    def test_lowest_common_ancestor(
        self, root_list: list[int | None], node_vals: list[int], expected_val: int
    ):
        result = run_lowest_common_ancestor(Solution, root_list, node_vals)
        assert_lowest_common_ancestor(result, expected_val)

    @pytest.mark.parametrize(
        "root_list, node_vals, expected_val",
        [
            ([0, *[x for i in range(1, 10000) for x in (None, i)]], [9999, 5000], 5000),
            ([0, *[x for i in range(1, 10000) for x in (None, i)]], [*range(9999, -1, -1)], 0),
            ([0, *[x for i in range(1, 10000) for x in (None, i)]], [9999], 9999),
            ([*range(10000)], [9999, 9998], 311),
            ([*range(10000)], [*range(8191, 10000)], 3),
            ([*range(10000)], [8191, 8192, 4095], 4095),
        ],
    )
    def test_lowest_common_ancestor_near_limits(
        self, root_list: list[int | None], node_vals: list[int], expected_val: int
    ):
        result = run_lowest_common_ancestor(Solution, root_list, node_vals)
        assert_lowest_common_ancestor(result, expected_val)
