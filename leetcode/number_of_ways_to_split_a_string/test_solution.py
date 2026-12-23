import pytest

from leetcode_py import logged_test

from .helpers import assert_num_ways, run_num_ways
from .solution import Solution


class TestNumberOfWaysToSplitAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("10101", 4),
            ("1001", 0),
            ("0000", 3),
            ("000", 1),
            ("111", 1),
            ("101", 0),
            ("100", 0),
            ("11111", 0),
            ("111111", 1),
            ("100100010100110", 12),
            ("00000", 6),
            ("0001110000", 1),
            ("1010100000", 4),
            ("0000010101", 4),
            ("100100100", 9),
            ("110011000011", 15),
        ],
    )
    def test_num_ways(self, s: str, expected: int):
        result = run_num_ways(Solution, s)
        assert_num_ways(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            ("0" * 100000, 999849973),
            ("1" * 99999, 1),
            ("1" * 100000, 0),
            ("1" + "0" * 49998 + "1" + "0" * 49999 + "1", 499949986),
            ("0" * 33333 + "111" + "0" * 66664, 1),
        ],
    )
    def test_num_ways_near_limits(self, s: str, expected: int):
        result = run_num_ways(Solution, s)
        assert_num_ways(result, expected)
