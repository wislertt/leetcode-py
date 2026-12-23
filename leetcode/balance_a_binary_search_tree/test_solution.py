import pytest

from leetcode_py import logged_test

from .helpers import assert_balance_bst, run_balance_bst
from .solution import Solution


class TestBalanceABinarySearchTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected_list",
        [
            ([1, None, 2, None, 3, None, 4, None, None], [2, 1, 3, None, None, None, 4]),
            ([2, 1, 3], [2, 1, 3]),
            ([1], [1]),
            ([100000], [100000]),
            ([1, None, 2], [2, 1]),
            ([2, 1], [2, 1]),
            ([1, None, 2, None, 3], [2, 1, 3]),
            ([3, 2, None, 1], [2, 1, 3]),
            ([1, None, 2, None, 3, None, 4, None, 5, None, 6, None, 7], [4, 2, 6, 1, 3, 5, 7]),
            ([50, 40, None, 30, None, 20, None, 10], [30, 20, 50, 10, None, 40]),
            ([4, 2, 6, 1, 3, 5, 7], [4, 2, 6, 1, 3, 5, 7]),
            ([1, None, 100000, 2], [2, 1, 100000]),
            ([86, 54, None, 23, 85, None, 42], [54, 42, 86, 23, None, 85]),
            (
                [83, 13, 99, None, 82, None, None, 42, None, 31, 52, 18],
                [52, 31, 83, 18, 42, 82, 99, 13],
            ),
            (
                [7, None, 71, 22, 89, 8, 37, 77, None, None, None, None, 47, 75, None, 44, 60],
                [47, 22, 75, 8, 44, 71, 89, 7, None, 37, None, 60, None, 77],
            ),
            (
                [
                    41,
                    38,
                    74,
                    17,
                    None,
                    54,
                    76,
                    16,
                    26,
                    51,
                    67,
                    None,
                    77,
                    7,
                    None,
                    None,
                    None,
                    None,
                    None,
                    55,
                    71,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    69,
                ],
                [54, 26, 71, 16, 41, 67, 76, 7, 17, 38, 51, 55, 69, 74, 77],
            ),
        ],
    )
    def test_balance_bst(self, root_list: list[int | None], expected_list: list[int | None]):
        result = run_balance_bst(Solution, root_list)
        assert_balance_bst(result, expected_list)

    @pytest.mark.parametrize(
        "root_list, expected_list",
        [
            pytest.param(
                [v for i in range(1, 10001) for v in (i, None)],
                [v for i in range(1, 10001) for v in (i, None)],
                id="right-chain",
            ),
            pytest.param(
                [100000, *(v for i in range(99999, 90000, -1) for v in (i, None))],
                [100000, *(v for i in range(99999, 90000, -1) for v in (i, None))],
                id="left-chain",
            ),
        ],
    )
    def test_balance_bst_near_limits(
        self, root_list: list[int | None], expected_list: list[int | None]
    ):
        result = run_balance_bst(Solution, root_list)
        assert_balance_bst(result, expected_list)
