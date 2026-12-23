import pytest

from leetcode_py import logged_test

from .helpers import assert_tiling_rectangle, run_tiling_rectangle
from .solution import Solution


class TestTilingARectangleWithTheFewestSquares:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, m, expected",
        [
            (2, 3, 3),
            (5, 8, 5),
            (11, 13, 6),
            (1, 1, 1),
            (1, 13, 13),
            (13, 1, 13),
            (13, 13, 1),
            (13, 11, 6),
            (12, 13, 7),
            (4, 6, 3),
            (6, 7, 5),
            (7, 9, 6),
            (9, 10, 6),
            (10, 11, 6),
            (8, 13, 6),
            (12, 8, 3),
            (2, 13, 8),
            (3, 3, 1),
        ],
    )
    def test_tiling_rectangle(self, n: int, m: int, expected: int):
        result = run_tiling_rectangle(Solution, n, m)
        assert_tiling_rectangle(result, expected)
