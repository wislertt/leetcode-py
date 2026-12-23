import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_base, run_sum_base
from .solution import Solution


class TestSumOfDigitsInBaseK:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, k, expected",
        [
            (34, 6, 9),
            (10, 10, 1),
            (1, 2, 1),
            (1, 10, 1),
            (100, 2, 3),
            (100, 10, 1),
            (99, 10, 18),
            (63, 2, 6),
            (64, 2, 1),
            (8, 9, 8),
            (9, 9, 1),
            (80, 3, 8),
            (81, 3, 1),
            (97, 7, 13),
            (100, 9, 4),
        ],
    )
    def test_sum_base(self, n: int, k: int, expected: int):
        result = run_sum_base(Solution, n, k)
        assert_sum_base(result, expected)
