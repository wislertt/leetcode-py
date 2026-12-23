import pytest

from leetcode_py import logged_test

from .helpers import assert_color_the_grid, run_color_the_grid
from .solution import Solution


class TestPaintingAGridWithThreeDifferentColors:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "m, n, expected",
        [
            (1, 1, 3),
            (1, 2, 6),
            (5, 5, 580986),
            (2, 1, 6),
            (2, 2, 18),
            (3, 2, 54),
            (2, 3, 54),
            (3, 3, 246),
            (4, 3, 1122),
            (5, 1, 48),
            (1, 10, 1536),
            (4, 4, 7812),
            (2, 500, 449593992),
            (1, 1000, 32634808),
            (3, 999, 672393158),
            (5, 1000, 408208448),
            (4, 1000, 281273229),
        ],
    )
    def test_color_the_grid(self, m: int, n: int, expected: int):
        result = run_color_the_grid(Solution, m, n)
        assert_color_the_grid(result, expected)
