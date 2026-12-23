import pytest

from leetcode_py import logged_test

from .helpers import assert_check_valid, run_check_valid
from .solution import Solution


class TestCheckIfEveryRowAndColumnContainsAllNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "matrix, expected",
        [
            ([[1, 2, 3], [3, 1, 2], [2, 3, 1]], True),
            ([[1, 1, 1], [1, 2, 3], [1, 2, 3]], False),
            ([[1]], True),
            ([[1, 2], [2, 1]], True),
            ([[2, 1], [1, 2]], True),
            ([[1, 1], [2, 2]], False),
            ([[1, 2], [1, 2]], False),
            ([[2, 2], [2, 2]], False),
            ([[1, 2, 3], [1, 2, 3], [1, 2, 3]], False),
            ([[1, 2, 3], [2, 3, 1], [3, 1, 2]], True),
            ([[2, 2, 2], [2, 2, 2], [2, 2, 2]], False),
            ([[1, 2, 3, 4], [2, 1, 4, 3], [3, 4, 1, 2], [4, 3, 2, 1]], True),
            ([[1, 2, 3, 4], [2, 3, 4, 1], [3, 4, 1, 2], [4, 1, 2, 2]], False),
            ([[1, 2, 4, 3], [2, 3, 1, 4], [3, 4, 2, 1], [4, 1, 3, 2]], True),
            ([[1, 2, 4, 3], [3, 2, 1, 4], [3, 4, 2, 1], [4, 1, 3, 2]], False),
            (
                [
                    [1, 3, 5, 4, 2],
                    [4, 1, 3, 2, 5],
                    [3, 5, 2, 1, 4],
                    [5, 2, 4, 3, 1],
                    [2, 4, 1, 5, 3],
                ],
                True,
            ),
            (
                [
                    [1, 3, 5, 4, 2],
                    [1, 4, 3, 2, 5],
                    [3, 5, 2, 1, 4],
                    [5, 2, 4, 3, 1],
                    [2, 4, 1, 5, 3],
                ],
                False,
            ),
        ],
    )
    def test_check_valid(self, matrix: list[list[int]], expected: bool):
        result = run_check_valid(Solution, matrix)
        assert_check_valid(result, expected)

    @pytest.mark.parametrize(
        "matrix, expected",
        [
            ([[(i + j) % 100 + 1 for j in range(100)] for i in range(100)], True),
            ([[j + 1 for j in range(100)] for i in range(100)], False),
            ([[i + 1 for j in range(100)] for i in range(100)], False),
            (
                [*[[(i + j) % 100 + 1 for j in range(100)] for i in range(100)][:99], [1] * 100],
                False,
            ),
        ],
    )
    def test_check_valid_near_limits(self, matrix: list[list[int]], expected: bool):
        result = run_check_valid(Solution, matrix)
        assert_check_valid(result, expected)
