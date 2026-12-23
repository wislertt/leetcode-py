import pytest

from leetcode_py import logged_test

from .helpers import assert_bitwise_complement, run_bitwise_complement
from .solution import Solution


class TestComplementOfBase10Integer:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (5, 2),
            (7, 0),
            (10, 5),
            (0, 1),
            (1, 0),
            (2, 1),
            (3, 0),
            (4, 3),
            (6, 1),
            (8, 7),
            (26, 5),
            (100, 27),
            (1000, 23),
            (4681, 3510),
            (12345, 4038),
            (65535, 0),
            (65536, 65535),
            (536870911, 0),
            (536870912, 536870911),
            (999999999, 73741824),
        ],
    )
    def test_bitwise_complement(self, n: int, expected: int):
        result = run_bitwise_complement(Solution, n)
        assert_bitwise_complement(result, expected)
