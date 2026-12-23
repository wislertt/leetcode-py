import pytest

from leetcode_py import logged_test

from .helpers import assert_has_valid_path, run_has_valid_path
from .solution import Solution


class TestCheckIfThereIsAValidPathInAGrid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[2, 4, 3], [6, 5, 2]], True),
            ([[1, 2, 1], [1, 2, 1]], False),
            ([[1, 1, 2]], False),
            ([[5]], True),
            ([[1, 1, 1]], True),
            ([[2], [2], [2]], True),
            ([[4, 3], [6, 5]], True),
            ([[4, 3, 1], [6, 5, 1]], False),
            ([[4, 1], [6, 1]], True),
            ([[5, 1], [1, 1]], False),
            ([[4, 1, 3], [2, 4, 5], [6, 5, 1]], False),
            ([[1, 1, 3], [1, 1, 5]], True),
            ([[1, 3, 4], [6, 6, 3]], True),
            ([[4, 6], [6, 5]], True),
            ([[1, 3, 6], [4, 6, 5]], True),
            ([[6, 3, 6, 2], [5, 4, 3, 4]], False),
            ([[2, 1, 6], [5, 3, 5]], False),
        ],
    )
    def test_has_valid_path(self, grid: list[list[int]], expected: bool):
        result = run_has_valid_path(Solution, grid)
        assert_has_valid_path(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[1] * 300], True),
            ([[2] for _ in range(300)], True),
            ([[1] * 300 for _ in range(300)], False),
            ([[1] * 299 + [3]] + [[4] + [1] * 298 + [5], [6] + [1] * 298 + [3]] * 149, True),
            (
                [
                    [1] * 299 + [3],
                    *([[4] + [1] * 298 + [5], [6] + [1] * 298 + [3]] * 149)[:-1],
                    [6] + [1] * 297 + [2, 3],
                ],
                False,
            ),
        ],
    )
    def test_has_valid_path_near_limits(self, grid: list[list[int]], expected: bool):
        result = run_has_valid_path(Solution, grid)
        assert_has_valid_path(result, expected)
