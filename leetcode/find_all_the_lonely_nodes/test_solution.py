import pytest

from leetcode_py import logged_test

from .helpers import assert_get_lonely_nodes, run_get_lonely_nodes
from .solution import Solution


class TestFindAllTheLonelyNodes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([1, 2, 3, None, 4], [4]),
            ([7, 1, 4, 6, None, 5, 3, None, None, None, None, None, 2], [6, 2]),
            (
                [11, 99, 88, 77, None, None, 66, 55, None, None, 44, 33, None, None, 22],
                [77, 55, 33, 66, 44, 22],
            ),
            ([1], []),
            ([1000000], []),
            ([1, 2], [2]),
            ([1, None, 2], [2]),
            ([1, 2, 3], []),
            ([1, 2, 3, 4, 5, 6, 7], []),
            ([5, 5, None, 5, None, 5], [5, 5, 5]),
            ([1, 2, 3, 4, None, None, 5], [4, 5]),
            ([1, None, 2, 3, 4], [2]),
            ([10, 20, 30, None, 40, 50, None, 60, None, None, 70], [40, 50, 60, 70]),
            ([1, 2, 3, 4, 5, 6], [6]),
        ],
    )
    def test_get_lonely_nodes(self, root_list: list[int | None], expected: list[int]):
        result = run_get_lonely_nodes(Solution, root_list)
        assert_get_lonely_nodes(result, expected)

    @pytest.mark.parametrize(
        "root_list, expected",
        [
            pytest.param(*([1] + [2, None] * 999, [2] * 999), id="left-chain"),
            pytest.param(*([1] + [None, 1000000] * 999, [1000000] * 999), id="right-chain"),
            pytest.param(*(list(range(1, 1001)), [1000]), id="complete"),
        ],
    )
    def test_get_lonely_nodes_near_limits(self, root_list: list[int | None], expected: list[int]):
        result = run_get_lonely_nodes(Solution, root_list)
        assert_get_lonely_nodes(result, expected)
