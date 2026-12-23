import pytest

from leetcode_py import logged_test

from .helpers import assert_clumsy, run_clumsy
from .solution import Solution


class TestClumsyFactorial:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (4, 7),
            (10, 12),
            (1, 1),
            (2, 2),
            (3, 6),
            (5, 7),
            (6, 8),
            (7, 6),
            (8, 9),
            (9, 11),
            (11, 10),
            (12, 13),
            (100, 101),
            (999, 998),
            (1914, 1916),
            (4746, 4748),
            (6679, 6678),
            (8270, 8272),
            (9997, 9999),
            (9998, 10000),
            (9999, 9998),
            (10000, 10001),
        ],
    )
    def test_clumsy(self, n: int, expected: int):
        result = run_clumsy(Solution, n)
        assert_clumsy(result, expected)
