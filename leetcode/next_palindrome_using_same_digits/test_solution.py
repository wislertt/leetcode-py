import pytest

from leetcode_py import logged_test

from .helpers import assert_next_palindrome, run_next_palindrome
from .solution import Solution


class TestNextPalindromeUsingSameDigits:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            ("1221", "2112"),
            ("32123", ""),
            ("45544554", "54455445"),
            ("1", ""),
            ("11", ""),
            ("121", ""),
            ("1111", ""),
            ("123321", "132231"),
            ("321123", ""),
            ("1001", ""),
            ("1200021", "2010102"),
            ("9229", ""),
            ("13531", "31513"),
            ("12344321", "12433421"),
            ("99811899", ""),
            ("1234554321", "1235445321"),
            ("120060021", "200161002"),
            ("2211001122", ""),
        ],
    )
    def test_next_palindrome(self, num: str, expected: str):
        result = run_next_palindrome(Solution, num)
        assert_next_palindrome(result, expected)

    @pytest.mark.parametrize(
        "num, expected",
        [
            pytest.param("1" * 100000, "", id="all-ones"),
            pytest.param("9" * 25000 + "1" * 50000 + "9" * 25000, "", id="descending-half"),
            pytest.param(
                "1" * 49999 + "22" + "1" * 49999,
                "1" * 49998 + "2112" + "1" * 49998,
                id="swap-at-middle",
            ),
            pytest.param("1" + "2" * 99998 + "1", "21" + "2" * 99996 + "12", id="move-front-digit"),
            pytest.param(
                "1" * 49998 + "232" + "1" * 49998,
                "1" * 49997 + "21312" + "1" * 49997,
                id="odd-length",
            ),
        ],
    )
    def test_next_palindrome_near_limits(self, num: str, expected: str):
        result = run_next_palindrome(Solution, num)
        assert_next_palindrome(result, expected)
