import pytest

from leetcode_py import logged_test

from .helpers import assert_max_side_length, run_max_side_length
from .solution import Solution


class TestMaximumSideLengthOfASquareWithSumLessThanOrEqualToThreshold:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, threshold, expected",
        [
            ([[1, 1, 3, 2, 4, 3, 2], [1, 1, 3, 2, 4, 3, 2], [1, 1, 3, 2, 4, 3, 2]], 4, 2),
            (
                [
                    [2, 2, 2, 2, 2],
                    [2, 2, 2, 2, 2],
                    [2, 2, 2, 2, 2],
                    [2, 2, 2, 2, 2],
                    [2, 2, 2, 2, 2],
                ],
                1,
                0,
            ),
            ([[0]], 0, 1),
            ([[1]], 0, 0),
            ([[10000]], 100000, 1),
            ([[1, 2, 3, 4, 5]], 5, 1),
            ([[7], [8], [9]], 6, 0),
            ([[1, 1], [1, 1]], 4, 2),
            ([[1, 1], [1, 1]], 3, 1),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 0, 3),
            ([[9, 9, 9], [9, 1, 1], [9, 1, 1]], 4, 2),
            ([[5, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 5]], 0, 2),
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 45, 3),
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 12, 2),
            (
                [[3, 5, 4, 1, 5, 4], [3, 4, 4, 4, 0, 0], [1, 2, 2, 1, 5, 2], [1, 4, 5, 4, 5, 3]],
                20,
                2,
            ),
            (
                [
                    [3, 1, 3, 2],
                    [3, 0, 3, 1],
                    [3, 0, 0, 0],
                    [0, 0, 3, 2],
                    [1, 2, 3, 0],
                    [2, 2, 2, 1],
                ],
                10,
                3,
            ),
            (
                [
                    [9, 1, 0, 3, 8],
                    [3, 2, 0, 1, 4],
                    [8, 2, 5, 2, 3],
                    [3, 9, 7, 6, 9],
                    [7, 8, 0, 8, 3],
                ],
                30,
                3,
            ),
            (
                [
                    [2, 2, 0, 2, 0, 2, 1, 2],
                    [1, 2, 0, 1, 1, 0, 0, 0],
                    [1, 0, 1, 1, 2, 0, 0, 1],
                    [0, 0, 2, 0, 2, 1, 2, 1],
                    [1, 1, 0, 1, 1, 2, 0, 0],
                    [1, 1, 1, 0, 1, 1, 0, 0],
                    [0, 2, 0, 2, 0, 2, 0, 2],
                ],
                14,
                4,
            ),
        ],
    )
    def test_max_side_length(self, mat: list[list[int]], threshold: int, expected: int):
        result = run_max_side_length(Solution, mat, threshold)
        assert_max_side_length(result, expected)

    @pytest.mark.parametrize(
        "mat, threshold, expected",
        [
            ([[0] * 300 for _ in range(300)], 0, 300),
            ([[10000] * 300 for _ in range(300)], 100000, 3),
            ([[10000] * 300 for _ in range(300)], 0, 0),
            ([[1] * 300 for _ in range(300)], 100000, 300),
            ([[(i + j) % 2 for j in range(300)] for i in range(300)], 20000, 200),
        ],
    )
    def test_max_side_length_near_limits(self, mat: list[list[int]], threshold: int, expected: int):
        result = run_max_side_length(Solution, mat, threshold)
        assert_max_side_length(result, expected)
