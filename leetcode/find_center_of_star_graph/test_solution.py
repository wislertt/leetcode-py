import pytest

from leetcode_py import logged_test

from .helpers import assert_find_center, run_find_center
from .solution import Solution


class TestFindCenterOfStarGraph:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "edges, expected",
        [
            ([[1, 2], [2, 3], [4, 2]], 2),
            ([[1, 2], [5, 1], [1, 3], [1, 4]], 1),
            ([[1, 2], [1, 3]], 1),
            ([[2, 1], [3, 1]], 1),
            ([[1, 2], [3, 2]], 2),
            ([[3, 1], [2, 3]], 3),
            ([[3, 1], [3, 2]], 3),
            ([[4, 1], [4, 2], [4, 3]], 4),
            ([[1, 4], [2, 4], [3, 4]], 4),
            ([[3, 5], [3, 2], [3, 1], [4, 3]], 3),
            ([[5, 6], [4, 6], [6, 3], [6, 1], [2, 6]], 6),
            ([[8, 4], [4, 2], [6, 4], [4, 1], [7, 4], [4, 3], [4, 5]], 4),
            ([[4, 3], [3, 5], [9, 3], [2, 3], [3, 1], [3, 6], [7, 3], [8, 3], [3, 10]], 3),
            (
                [
                    [12, 1],
                    [2, 12],
                    [10, 12],
                    [5, 12],
                    [12, 6],
                    [7, 12],
                    [12, 8],
                    [3, 12],
                    [11, 12],
                    [4, 12],
                    [9, 12],
                ],
                12,
            ),
        ],
    )
    def test_find_center(self, edges: list[list[int]], expected: int):
        result = run_find_center(Solution, edges)
        assert_find_center(result, expected)

    @pytest.mark.parametrize(
        "edges, expected",
        [
            pytest.param([[1, i] for i in range(2, 100001)], 1, id="first-center"),
            pytest.param([[i, 100000] for i in range(1, 100000)], 100000, id="last-center"),
        ],
    )
    def test_find_center_near_limits(self, edges: list[list[int]], expected: int):
        result = run_find_center(Solution, edges)
        assert_find_center(result, expected)
