import pytest

from leetcode_py import logged_test

from .helpers import assert_count_pyramids, run_count_pyramids
from .solution import Solution


class TestCountFertilePyramidsInALand:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[0, 1, 1, 0], [1, 1, 1, 1]], 2),
            ([[1, 1, 1], [1, 1, 1]], 2),
            ([[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]], 13),
            ([[0]], 0),
            ([[1]], 0),
            ([[1, 1, 1, 1, 1]], 0),
            ([[1], [1], [1]], 0),
            ([[0, 0, 0], [0, 0, 0]], 0),
            ([[0, 1, 0], [1, 1, 1]], 1),
            ([[1, 1, 1], [0, 1, 0]], 1),
            ([[0, 0, 1, 0, 0], [0, 1, 1, 1, 0], [1, 1, 1, 1, 1]], 6),
            (
                [
                    [1, 1, 1, 1, 1],
                    [1, 1, 1, 1, 1],
                    [1, 1, 1, 1, 1],
                    [1, 1, 1, 1, 1],
                    [1, 1, 1, 1, 1],
                ],
                30,
            ),
            ([[1, 0, 1], [1, 1, 1]], 0),
            ([[1, 1, 0, 0], [1, 1, 1, 0], [1, 1, 1, 0]], 3),
            ([[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 0]], 20),
            (
                [
                    [1, 0, 1, 0, 1],
                    [1, 1, 1, 1, 0],
                    [1, 1, 1, 1, 1],
                    [0, 1, 1, 0, 1],
                    [0, 1, 1, 1, 1],
                ],
                10,
            ),
        ],
    )
    def test_count_pyramids(self, grid: list[list[int]], expected: int):
        result = run_count_pyramids(Solution, grid)
        assert_count_pyramids(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            pytest.param([[1] * 1000 for _ in range(100)], 9233400, id="wide-all-fertile"),
            pytest.param([[1] * 100 for _ in range(1000)], 4816700, id="tall-all-fertile"),
            pytest.param([[0] * 1000 for _ in range(100)], 0, id="all-barren"),
            pytest.param([[1] * 316 for _ in range(316)], 13047956, id="square-all-fertile"),
        ],
    )
    def test_count_pyramids_near_limits(self, grid: list[list[int]], expected: int):
        result = run_count_pyramids(Solution, grid)
        assert_count_pyramids(result, expected)
