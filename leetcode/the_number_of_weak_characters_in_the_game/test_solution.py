import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_weak_characters, run_number_of_weak_characters
from .solution import Solution


class TestTheNumberOfWeakCharactersInTheGame:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "properties, expected",
        [
            ([[5, 5], [6, 3], [3, 6]], 0),
            ([[2, 2], [3, 3]], 1),
            ([[1, 5], [10, 4], [4, 3]], 1),
            ([[1, 1], [1, 1]], 0),
            ([[1, 1], [2, 1]], 0),
            ([[1, 1], [1, 2]], 0),
            ([[1, 1], [100000, 100000]], 1),
            ([[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]], 4),
            ([[5, 5], [4, 4], [3, 3], [2, 2], [1, 1]], 4),
            ([[1, 5], [2, 4], [3, 3], [4, 2], [5, 1]], 0),
            ([[7, 9], [10, 7], [6, 9], [10, 4], [7, 5], [7, 10]], 2),
            ([[3, 3], [3, 3], [4, 4], [4, 4]], 2),
            ([[2, 10], [3, 1], [3, 2], [4, 3]], 2),
            ([[4, 4], [3, 2], [4, 1], [3, 3]], 2),
            ([[6, 3], [4, 6], [1, 1], [5, 3], [5, 1], [4, 1]], 3),
            ([[3, 6], [5, 6], [5, 9], [7, 1], [9, 5], [10, 2], [7, 6], [4, 5]], 3),
            (
                [
                    [1, 7],
                    [6, 5],
                    [10, 2],
                    [10, 10],
                    [8, 2],
                    [10, 8],
                    [12, 12],
                    [5, 4],
                    [6, 3],
                    [10, 7],
                ],
                9,
            ),
        ],
    )
    def test_number_of_weak_characters(self, properties: list[list[int]], expected: int):
        result = run_number_of_weak_characters(Solution, properties)
        assert_number_of_weak_characters(result, expected)

    @pytest.mark.parametrize(
        "properties, expected",
        [
            ([[i, i] for i in range(1, 100000 + 1)], 99999),
            ([[i, 100000 + 1 - i] for i in range(1, 100000 + 1)], 0),
            ([[100000, 100000]] * 100000, 0),
            ([[1, 1]] * (100000 - 1) + [[100000, 100000]], 99999),
        ],
    )
    def test_number_of_weak_characters_near_limits(
        self, properties: list[list[int]], expected: int
    ):
        result = run_number_of_weak_characters(Solution, properties)
        assert_number_of_weak_characters(result, expected)
