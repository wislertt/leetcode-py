import pytest

from leetcode_py import logged_test

from .helpers import assert_max_product, run_max_product
from .solution import Solution


class TestMaximumProductOfTheLengthOfTwoPalindromicSubstrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("ababbb", 9),
            ("zaaaxbbby", 9),
            ("aa", 1),
            ("ab", 1),
            ("aaa", 1),
            ("aaaa", 3),
            ("abacaba", 9),
            ("aaaaaaaa", 15),
            ("abcde", 1),
            ("aaaaabc", 5),
            ("abcaaaaa", 5),
            ("racecarxlevel", 35),
            ("abaxyzzyxcdc", 9),
            ("ggbswiymmlevhhkbdhntcomo", 3),
            ("bbbbbbbbbbaa", 25),
            ("baaaababaababbbabbbaaaaaaaaaaa", 81),
            ("baacacbbcbbbabbbcbabbbacc", 55),
            ("bbaaaabaaabbbbbaaaaaaaabbbbbabaaabaaaabaaabaa", 99),
        ],
    )
    def test_max_product(self, s: str, expected: int):
        result = run_max_product(Solution, s)
        assert_max_product(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 100000, 2499999999, id="all-a"),
            pytest.param("ab" * 50000, 2499999999, id="alternating"),
            pytest.param("abc" * 33333, 1, id="no-long-palindrome"),
            pytest.param("a" * 49999 + "b" + "c" * 49999, 2499900001, id="two-blocks"),
        ],
    )
    def test_max_product_near_limits(self, s: str, expected: int):
        result = run_max_product(Solution, s)
        assert_max_product(result, expected)
