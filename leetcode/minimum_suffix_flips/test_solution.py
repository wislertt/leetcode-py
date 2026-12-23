import pytest

from leetcode_py import logged_test

from .helpers import assert_min_flips, run_min_flips
from .solution import Solution


class TestMinimumSuffixFlips:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "target, expected",
        [
            ("10111", 3),
            ("101", 3),
            ("00000", 0),
            ("0", 0),
            ("1", 1),
            ("01", 1),
            ("10", 2),
            ("11111", 1),
            ("00001", 1),
            ("10000", 2),
            ("010101", 5),
            ("101010", 6),
            ("000111000", 2),
            ("110011001100", 6),
            ("10011111", 3),
            ("1111001011", 5),
            ("001011011111", 5),
        ],
    )
    def test_min_flips(self, target: str, expected: int):
        result = run_min_flips(Solution, target)
        assert_min_flips(result, expected)

    @pytest.mark.parametrize(
        "target, expected",
        [
            pytest.param("0" * 100000, 0, id="all-zeros"),
            pytest.param("1" * 100000, 1, id="all-ones"),
            pytest.param("10" * 50000, 100000, id="alternating-10"),
            pytest.param("01" * 50000, 99999, id="alternating-01"),
        ],
    )
    def test_min_flips_near_limits(self, target: str, expected: int):
        result = run_min_flips(Solution, target)
        assert_min_flips(result, expected)
