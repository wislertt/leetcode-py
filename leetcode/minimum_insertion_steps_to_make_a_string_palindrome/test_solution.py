import pytest

from leetcode_py import logged_test

from .helpers import assert_min_insertions, run_min_insertions
from .solution import Solution


class TestMinimumInsertionStepsToMakeAStringPalindrome:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("zzazz", 0),
            ("mbadm", 2),
            ("leetcode", 5),
            ("a", 0),
            ("aa", 0),
            ("ab", 1),
            ("aba", 0),
            ("abc", 2),
            ("aab", 1),
            ("abca", 1),
            ("abcd", 3),
            ("abcba", 0),
            ("aaabbb", 3),
            ("abcdefg", 6),
            ("google", 2),
            ("cccbacccc", 2),
            ("caacbccbcaabac", 2),
            ("abccaccbaacbacccacca", 4),
        ],
    )
    def test_min_insertions(self, s: str, expected: int):
        result = run_min_insertions(Solution, s)
        assert_min_insertions(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 500, 0, id="all-a"),
            pytest.param("ab" * 250, 1, id="alternating"),
            pytest.param("a" * 250 + "b" * 250, 250, id="two-halves"),
            pytest.param(("abcdefghijklmnopqrstuvwxyz" * 20)[:500], 461, id="repeated-alphabet"),
        ],
    )
    def test_min_insertions_near_limits(self, s: str, expected: int):
        result = run_min_insertions(Solution, s)
        assert_min_insertions(result, expected)
