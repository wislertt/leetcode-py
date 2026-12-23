import pytest

from leetcode_py import logged_test

from .helpers import assert_find_distance, run_find_distance
from .solution import Solution


class TestFindDistanceInABinaryTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, p, q, expected",
        [
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 0, 3),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 7, 2),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 5, 0),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 7, 8, 5),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 6, 4, 3),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 4, 7, 2),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 3, 4, 3),
            ([1], 1, 1, 0),
            ([0, 1000000000], 1000000000, 0, 1),
            ([1, 2, 3], 2, 3, 2),
            ([1, None, 2, None, 3, None, 4], 4, 1, 3),
            ([1, 2, None, 3, None, 4], 2, 4, 2),
            ([1, 2, 3, 4, 5, 6, 7], 4, 7, 4),
            ([1, 2, 3, 4, 5, 6, 7], 4, 5, 2),
            ([10, 5, 15, 3, 7, None, 18, 1], 1, 18, 5),
        ],
    )
    def test_find_distance(self, root_list: list[int | None], p: int, q: int, expected: int):
        result = run_find_distance(Solution, root_list, p, q)
        assert_find_distance(result, expected)

    @pytest.mark.parametrize(
        "root_list, p, q, expected",
        [
            pytest.param(
                [0] + [v for i in range(1, 10000) for v in (None, i)],
                0,
                9999,
                9999,
                id="right-chain",
            ),
            pytest.param(
                [0, 1] + [v for i in range(2, 10000) for v in (None, i)],
                9999,
                0,
                9999,
                id="left-chain",
            ),
            pytest.param(list(range(10000)), 9999, 8191, 22, id="complete-tree"),
        ],
    )
    def test_find_distance_near_limits(
        self, root_list: list[int | None], p: int, q: int, expected: int
    ):
        result = run_find_distance(Solution, root_list, p, q)
        assert_find_distance(result, expected)
