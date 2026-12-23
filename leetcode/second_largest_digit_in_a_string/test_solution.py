import pytest

from leetcode_py import logged_test

from .helpers import assert_second_highest, run_second_highest
from .solution import Solution


class TestSecondLargestDigitInAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("dfa12321afd", 2),
            ("abc1111", -1),
            ("a", -1),
            ("7", -1),
            ("10", 0),
            ("09", 0),
            ("abcxyz", -1),
            ("9999999", -1),
            ("0123456789", 8),
            ("9876543210", 8),
            ("a9b9c8", 8),
            ("z0z0z", -1),
            ("a89x204b945", 8),
            ("7a0z", 0),
            ("zz37z67bc0zx", 6),
            ("cxy10", 0),
        ],
    )
    def test_second_highest(self, s: str, expected: int):
        result = run_second_highest(Solution, s)
        assert_second_highest(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 500, -1, id="all-letters"),
            pytest.param("9" * 499 + "0", 0, id="nines-then-zero"),
            pytest.param("0123456789" * 50, 8, id="all-digits-repeated"),
        ],
    )
    def test_second_highest_near_limits(self, s: str, expected: int):
        result = run_second_highest(Solution, s)
        assert_second_highest(result, expected)
