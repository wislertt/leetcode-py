import pytest

from leetcode_py import logged_test

from .helpers import assert_are_occurrences_equal, run_are_occurrences_equal
from .solution import Solution


class TestCheckIfAllCharactersHaveEqualNumberOfOccurrences:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("abacbc", True),
            ("aaabb", False),
            ("a", True),
            ("z", True),
            ("aa", True),
            ("ab", True),
            ("aab", False),
            ("abc", True),
            ("aabbcc", True),
            ("aabbccc", False),
            ("abcabcabc", True),
            ("abcabcabcd", False),
            ("zzzzyyyy", True),
            ("aaaaab", False),
            ("abcdefghijklmnopqrstuvwxyz", True),
            ("abcdefghijklmnopqrstuvwxyza", False),
        ],
    )
    def test_are_occurrences_equal(self, s: str, expected: bool):
        result = run_are_occurrences_equal(Solution, s)
        assert_are_occurrences_equal(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 1000, True, id="all-a"),
            pytest.param("abcdefghij" * 100, True, id="ten-letters-even"),
            pytest.param("a" * 999 + "b", False, id="one-odd-out"),
            pytest.param("ab" * 499 + "aa", False, id="off-by-two"),
            pytest.param("abcdefghijklmnopqrstuvwxy" * 40, True, id="25-letters-even"),
        ],
    )
    def test_are_occurrences_equal_near_limits(self, s: str, expected: bool):
        result = run_are_occurrences_equal(Solution, s)
        assert_are_occurrences_equal(result, expected)
