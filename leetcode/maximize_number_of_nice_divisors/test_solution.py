import pytest

from leetcode_py import logged_test

from .helpers import assert_max_nice_divisors, run_max_nice_divisors
from .solution import Solution


class TestMaximizeNumberOfNiceDivisors:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "prime_factors, expected",
        [
            (5, 6),
            (8, 18),
            (1, 1),
            (2, 2),
            (3, 3),
            (4, 4),
            (6, 9),
            (7, 12),
            (9, 27),
            (10, 36),
            (11, 54),
            (57, 162261460),
            (58, 549681949),
            (59, 324522920),
            (100, 703522804),
            (1000, 620946522),
            (100000, 13780492),
            (999999998, 448567593),
            (999999999, 172851386),
            (1000000000, 897135186),
        ],
    )
    def test_max_nice_divisors(self, prime_factors: int, expected: int):
        result = run_max_nice_divisors(Solution, prime_factors)
        assert_max_nice_divisors(result, expected)
