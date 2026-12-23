import pytest

from leetcode_py import logged_test

from .helpers import assert_find_farmland, run_find_farmland
from .solution import Solution


class TestFindAllGroupsOfFarmland:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "land, expected",
        [
            ([[1, 0, 0], [0, 1, 1], [0, 1, 1]], [[0, 0, 0, 0], [1, 1, 2, 2]]),
            ([[1, 1], [1, 1]], [[0, 0, 1, 1]]),
            ([[0]], []),
            ([[1]], [[0, 0, 0, 0]]),
            ([[1, 1, 1, 1]], [[0, 0, 0, 3]]),
            ([[1], [1], [0], [1]], [[0, 0, 1, 0], [3, 0, 3, 0]]),
            ([[1, 0, 1, 0, 1]], [[0, 0, 0, 0], [0, 2, 0, 2], [0, 4, 0, 4]]),
            ([[1, 0], [0, 1]], [[0, 0, 0, 0], [1, 1, 1, 1]]),
            ([[0, 0, 0], [0, 0, 0]], []),
            (
                [[1, 0, 1], [0, 0, 0], [1, 0, 1]],
                [[0, 0, 0, 0], [0, 2, 0, 2], [2, 0, 2, 0], [2, 2, 2, 2]],
            ),
            ([[1, 1, 0, 1], [1, 1, 0, 1], [0, 0, 0, 1]], [[0, 0, 1, 1], [0, 3, 2, 3]]),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 1]], [[2, 2, 2, 2]]),
            ([[0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 1, 1, 0], [0, 0, 1, 1, 0]], [[2, 2, 3, 3]]),
            (
                [
                    [0, 0, 0, 1, 1, 1],
                    [1, 0, 0, 1, 1, 1],
                    [1, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 1],
                    [0, 0, 0, 0, 0, 1],
                    [1, 1, 1, 0, 0, 0],
                ],
                [[0, 3, 1, 5], [1, 0, 2, 0], [3, 5, 4, 5], [5, 0, 5, 2]],
            ),
            (
                [
                    [0, 0, 0, 1],
                    [0, 0, 0, 1],
                    [0, 0, 0, 0],
                    [0, 0, 0, 0],
                    [0, 0, 0, 1],
                    [0, 0, 0, 1],
                    [0, 1, 0, 1],
                ],
                [[0, 3, 1, 3], [4, 3, 6, 3], [6, 1, 6, 1]],
            ),
        ],
    )
    def test_find_farmland(self, land: list[list[int]], expected: list[list[int]]):
        result = run_find_farmland(Solution, land)
        assert_find_farmland(result, expected)

    @pytest.mark.parametrize(
        "land, expected",
        [
            pytest.param([[1] * 300 for _ in range(300)], [[0, 0, 299, 299]], id="all-farmland"),
            pytest.param([[0] * 300 for _ in range(300)], [], id="all-forest"),
            pytest.param(
                [[(r + c + 1) % 2 for c in range(300)] for r in range(300)],
                [[r, c, r, c] for r in range(300) for c in range(300) if (r + c) % 2 == 0],
                id="checkerboard",
            ),
            pytest.param([[1] * 300], [[0, 0, 0, 299]], id="single-row"),
            pytest.param([[1] for _ in range(300)], [[0, 0, 299, 0]], id="single-column"),
        ],
    )
    def test_find_farmland_near_limits(self, land: list[list[int]], expected: list[list[int]]):
        result = run_find_farmland(Solution, land)
        assert_find_farmland(result, expected)
