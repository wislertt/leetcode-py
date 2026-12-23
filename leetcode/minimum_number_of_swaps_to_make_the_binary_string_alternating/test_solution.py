import pytest

from leetcode_py import logged_test

from .helpers import assert_min_swaps, run_min_swaps
from .solution import Solution


class TestMinimumNumberOfSwapsToMakeTheBinaryStringAlternating:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("111000", 1),
            ("010", 0),
            ("1110", -1),
            ("0", 0),
            ("1", 0),
            ("10", 0),
            ("01", 0),
            ("00", -1),
            ("11", -1),
            ("0011", 1),
            ("1100", 1),
            ("100", 1),
            ("001", 1),
            ("110", 1),
            ("0001", -1),
            ("00011", 1),
            ("11100", 1),
            ("00001111", 2),
            ("10101010", 0),
            ("0110", 1),
            ("1111000000", -1),
            ("000111000111", 2),
            ("1001001101", 2),
        ],
    )
    def test_min_swaps(self, s: str, expected: int):
        result = run_min_swaps(Solution, s)
        assert_min_swaps(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("10" * 500, 0, id="alternating-1000"),
            pytest.param("1" * 500 + "0" * 500, 250, id="two-blocks-1000"),
            pytest.param("0" * 499 + "1" * 500, 250, id="two-blocks-999"),
            pytest.param("1" * 1000, -1, id="all-ones-1000"),
        ],
    )
    def test_min_swaps_near_limits(self, s: str, expected: int):
        result = run_min_swaps(Solution, s)
        assert_min_swaps(result, expected)
