import pytest

from leetcode_py import logged_test

from .helpers import assert_sufficient_subset, run_sufficient_subset
from .solution import Solution


class TestInsufficientNodesInRootToLeafPaths:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, limit, expected_list",
        [
            (
                [1, 2, 3, 4, -99, -99, 7, 8, 9, -99, -99, 12, 13, -99, 14],
                1,
                [1, 2, 3, 4, None, None, 7, 8, 9, None, 14],
            ),
            (
                [5, 4, 8, 11, None, 17, 4, 7, 1, None, None, 5, 3],
                22,
                [5, 4, 8, 11, None, 17, 4, 7, None, None, None, 5],
            ),
            ([1, 2, -3, -5, None, 4, None], -1, [1, None, -3, 4]),
            ([1], 1, [1]),
            ([1], 2, []),
            ([-5], -5, [-5]),
            ([0], 0, [0]),
            ([1, 2, 3], 10, []),
            ([1, 2, 3], 4, [1, None, 3]),
            ([1, 2, 3], 3, [1, 2, 3]),
            ([5, -6, -6], 0, []),
            ([10, 5, None, -20], 0, []),
            ([1, None, 2, None, 3, None, 4], 10, [1, None, 2, None, 3, None, 4]),
            ([1, None, 2, None, 3, None, 4], 11, []),
            ([2, 2, 2, 2, 2, 2, 2], 6, [2, 2, 2, 2, 2, 2, 2]),
            ([100000, 100000, -100000], 200000, [100000, 100000]),
            ([-100000, -100000, -100000], -1000000000, [-100000, -100000, -100000]),
            ([100000, 100000, 100000], 1000000000, []),
            (
                [8, -1, None, 3, 2, -5, -2, 8, -1, 8, -9, None, -2, 8],
                2,
                [8, -1, None, 3, 2, -5, -2, 8, -1, 8, None, None, -2, 8],
            ),
            ([7, None, 1, None, 6, 0, 6, -1, -9, 5], 15, [7, None, 1, None, 6, None, 6, 5]),
            ([-3, 8, None, 6, -7, 5, 1, 7], 9, [-3, 8, None, 6, None, 5, 1]),
            (
                [9, -1, 6, 5, -7, None, 8, 8, 2, None, None, 8],
                15,
                [9, -1, 6, 5, None, None, 8, 8, 2, 8],
            ),
            (
                [-1, -6, -3, 3, -1, 6, -1, 6, -1, 4, 11, None, 6],
                6,
                [-1, None, -3, 6, None, None, 6],
            ),
            ([-3, 12, -6, -4, 6, -7, None, None, -3, -9], 5, [-3, 12, None, None, 6, -9]),
            ([1, None] * 5000, 5000, [1, None] * 5000),
        ],
    )
    def test_sufficient_subset(
        self, root_list: list[int | None], limit: int, expected_list: list[int | None]
    ):
        result = run_sufficient_subset(Solution, root_list, limit)
        assert_sufficient_subset(result, expected_list)
