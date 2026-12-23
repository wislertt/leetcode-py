import pytest

from leetcode_py import logged_test

from .helpers import assert_nth_ugly_number, run_nth_ugly_number
from .solution import Solution


class TestUglyNumberIII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, a, b, c, expected",
        [
            (3, 2, 3, 5, 4),
            (4, 2, 3, 4, 6),
            (5, 2, 11, 13, 10),
            (1, 1, 1, 1, 1),
            (1, 7, 5, 9, 5),
            (10, 3, 3, 3, 30),
            (7, 6, 4, 2, 14),
            (8, 4, 6, 10, 20),
            (12, 15, 10, 6, 45),
            (22, 2, 3, 5, 30),
            (23, 5, 3, 2, 32),
            (100, 7, 11, 13, 352),
            (1000, 12, 18, 30, 8184),
            (1, 1000000000, 1000000000, 1, 1),
            (2, 1000000, 1000000, 1000000, 2000000),
            (1, 999999937, 999999937, 1, 1),
            (5, 40000, 50000, 60000, 100000),
            (1999, 1000000, 1000000, 1000000, 1999000000),
            (1000000000, 1, 1, 1, 1000000000),
            (1000000000, 2, 2, 2, 2000000000),
            (1000000000, 2, 3, 4, 1500000000),
            (1000000000, 2, 217983653, 336916467, 1999999984),
            (1000000000, 1, 1000000000, 1000000000, 1000000000),
        ],
    )
    def test_nth_ugly_number(self, n: int, a: int, b: int, c: int, expected: int):
        result = run_nth_ugly_number(Solution, n, a, b, c)
        assert_nth_ugly_number(result, expected)
