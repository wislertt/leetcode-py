import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_good, run_maximum_good
from .solution import Solution


class TestMaximumGoodPeopleBasedOnStatements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "statements, expected",
        [
            ([[2, 1, 2], [1, 2, 2], [2, 0, 2]], 2),
            ([[2, 0], [0, 2]], 1),
            ([[2, 2], [2, 2]], 2),
            ([[2, 1], [1, 2]], 2),
            ([[2, 1], [0, 2]], 1),
            ([[2, 0], [2, 2]], 1),
            ([[2, 1, 1], [1, 2, 1], [1, 1, 2]], 3),
            ([[2, 0, 0], [0, 2, 0], [0, 0, 2]], 1),
            ([[2, 1, 2], [2, 2, 1], [0, 2, 2]], 2),
            ([[2, 1, 0, 0], [1, 2, 0, 0], [0, 0, 2, 1], [0, 0, 1, 2]], 2),
            ([[2, 2, 2, 2], [0, 2, 2, 2], [0, 2, 2, 2], [0, 2, 2, 2]], 3),
            ([[2, 0, 2, 2], [1, 2, 2, 2], [2, 2, 2, 0], [0, 2, 2, 2]], 2),
            (
                [
                    [2, 2, 2, 0, 0],
                    [2, 2, 2, 2, 1],
                    [2, 2, 2, 2, 1],
                    [2, 1, 2, 2, 2],
                    [2, 2, 2, 1, 2],
                ],
                4,
            ),
            (
                [
                    [2, 1, 2, 2, 2, 2],
                    [0, 2, 0, 2, 2, 1],
                    [2, 2, 2, 2, 2, 2],
                    [1, 2, 2, 2, 2, 2],
                    [2, 0, 2, 2, 2, 2],
                    [0, 2, 2, 2, 2, 2],
                ],
                3,
            ),
            (
                [
                    [2, 2, 1, 2, 1, 0, 2],
                    [2, 2, 2, 2, 2, 2, 2],
                    [1, 1, 2, 2, 2, 2, 2],
                    [2, 1, 2, 2, 2, 2, 2],
                    [2, 0, 2, 2, 2, 2, 1],
                    [2, 0, 2, 2, 2, 2, 2],
                    [2, 2, 2, 2, 2, 2, 2],
                ],
                3,
            ),
        ],
    )
    def test_maximum_good(self, statements: list[list[int]], expected: int):
        result = run_maximum_good(Solution, statements)
        assert_maximum_good(result, expected)

    @pytest.mark.parametrize(
        "statements, expected",
        [
            ([[2] * 15 for _ in range(15)], 15),
            ([[2 if i == j else 1 for j in range(15)] for i in range(15)], 15),
            ([[2 if i == j else 0 for j in range(15)] for i in range(15)], 1),
            ([[2 if i == j else int((i < 9) == (j < 9)) for j in range(15)] for i in range(15)], 9),
            ([[0 if j == i + 1 else 2 for j in range(15)] for i in range(15)], 8),
        ],
    )
    def test_maximum_good_near_limits(self, statements: list[list[int]], expected: int):
        result = run_maximum_good(Solution, statements)
        assert_maximum_good(result, expected)
