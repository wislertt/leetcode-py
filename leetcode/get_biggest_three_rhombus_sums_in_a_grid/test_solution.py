import pytest

from leetcode_py import logged_test

from .helpers import assert_get_biggest_three, run_get_biggest_three
from .solution import Solution


class TestGetBiggestThreeRhombusSumsInAGrid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            (
                [
                    [3, 4, 5, 1, 3],
                    [3, 3, 4, 2, 3],
                    [20, 30, 200, 40, 10],
                    [1, 5, 5, 4, 1],
                    [4, 3, 2, 2, 5],
                ],
                [228, 216, 211],
            ),
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [20, 9, 8]),
            ([[7, 7, 7]], [7]),
            ([[1]], [1]),
            ([[100000]], [100000]),
            ([[5], [3], [5], [1]], [5, 3, 1]),
            ([[1, 2]], [2, 1]),
            ([[4, 4], [4, 4]], [4]),
            ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], [4, 1]),
            ([[1, 9, 1], [9, 1, 9], [1, 9, 1]], [36, 9, 1]),
            ([[9, 8, 7, 6, 5]], [9, 8, 7]),
            (
                [[100000, 100000, 100000], [100000, 100000, 100000], [100000, 100000, 100000]],
                [400000, 100000],
            ),
            ([[18, 10, 4, 14], [11, 10, 13, 23], [12, 7, 13, 28]], [50, 41, 28]),
            ([[23, 22, 27], [18, 9, 1], [24, 5, 10], [5, 24, 9]], [67, 46, 27]),
            (
                [
                    [5, 12, 10, 24, 1],
                    [1, 24, 16, 27, 1],
                    [8, 11, 20, 23, 1],
                    [24, 17, 24, 1, 24],
                    [4, 24, 26, 22, 22],
                ],
                [114, 93, 83],
            ),
            (
                [
                    [13, 28, 1, 4, 25, 5, 4],
                    [11, 22, 4, 23, 7, 28, 23],
                    [7, 1, 22, 27, 5, 10, 5],
                    [22, 21, 29, 27, 15, 21, 4],
                    [30, 28, 10, 10, 16, 1, 8],
                ],
                [167, 116, 81],
            ),
            (
                [
                    [11, 17, 27, 30, 28],
                    [11, 1, 24, 14, 20],
                    [5, 4, 12, 26, 15],
                    [30, 15, 22, 17, 22],
                    [22, 3, 14, 18, 8],
                    [29, 26, 4, 3, 16],
                    [30, 22, 17, 13, 19],
                ],
                [131, 120, 108],
            ),
        ],
    )
    def test_get_biggest_three(self, grid: list[list[int]], expected: list[int]):
        result = run_get_biggest_three(Solution, grid)
        assert_get_biggest_three(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            pytest.param(
                [[100000] * 50 for _ in range(50)], [9600000, 9200000, 8800000], id="all-max"
            ),
            pytest.param([[1] * 50 for _ in range(50)], [96, 92, 88], id="all-ones"),
            pytest.param(
                [[r * 50 + c + 1 for c in range(50)] for r in range(50)],
                [122496, 122400, 122084],
                id="increasing",
            ),
            pytest.param([list(range(1, 51))], [50, 49, 48], id="single-row"),
            pytest.param([[v] for v in range(1, 51)], [50, 49, 48], id="single-column"),
        ],
    )
    def test_get_biggest_three_near_limits(self, grid: list[list[int]], expected: list[int]):
        result = run_get_biggest_three(Solution, grid)
        assert_get_biggest_three(result, expected)
