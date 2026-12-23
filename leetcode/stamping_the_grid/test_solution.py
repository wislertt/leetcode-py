import pytest

from leetcode_py import logged_test

from .helpers import assert_possible_to_stamp, run_possible_to_stamp
from .solution import Solution


class TestStampingTheGrid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, stamp_height, stamp_width, expected",
        [
            ([[1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]], 4, 3, True),
            ([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], 2, 2, False),
            ([[0]], 1, 1, True),
            ([[1]], 1, 1, True),
            ([[1]], 5, 5, True),
            ([[0]], 2, 1, False),
            ([[0]], 1, 2, False),
            ([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], 1, 1, True),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 3, 3, True),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 2, 2, True),
            ([[0, 0, 0, 1, 0, 0, 0]], 1, 3, True),
            ([[0, 0, 0, 1, 0, 0]], 1, 3, False),
            ([[0, 0], [0, 0], [1, 1], [0, 0], [0, 0]], 2, 2, True),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 1]], 2, 2, True),
            ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], 2, 2, False),
            ([[1, 1], [1, 1]], 3, 3, True),
            (
                [
                    [0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 1],
                    [0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0],
                ],
                2,
                3,
                True,
            ),
            ([[0, 0, 0, 1, 0], [0, 0, 0, 0, 0], [0, 1, 0, 0, 0], [1, 1, 0, 0, 1]], 3, 1, False),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 0], [1, 0, 0]], 2, 1, True),
            ([[0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]], 3, 2, False),
        ],
    )
    def test_possible_to_stamp(
        self, grid: list[list[int]], stamp_height: int, stamp_width: int, expected: bool
    ):
        result = run_possible_to_stamp(Solution, grid, stamp_height, stamp_width)
        assert_possible_to_stamp(result, expected)

    @pytest.mark.parametrize(
        "grid, stamp_height, stamp_width, expected",
        [
            ([[0] * 100000 for _ in range(2)], 2, 100000, True),
            ([[0] * 100000 for _ in range(2)], 3, 1, False),
            ([[0] * 2 for _ in range(100000)], 100000, 2, True),
            ([[0] * 99999 + [1], [0] * 100000], 2, 2, False),
            ([[0] * 500 for _ in range(400)], 1, 1, True),
        ],
    )
    def test_possible_to_stamp_near_limits(
        self, grid: list[list[int]], stamp_height: int, stamp_width: int, expected: bool
    ):
        result = run_possible_to_stamp(Solution, grid, stamp_height, stamp_width)
        assert_possible_to_stamp(result, expected)
