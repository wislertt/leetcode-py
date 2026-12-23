import pytest

from leetcode_py import logged_test

from .helpers import assert_check_partitioning, run_check_partitioning
from .solution import Solution


class TestPalindromePartitioningIV:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("abcbdd", True),
            ("bcbddxy", False),
            ("aaa", True),
            ("abc", True),
            ("aab", True),
            ("aba", True),
            ("abaa", True),
            ("abcd", False),
            ("aaaa", True),
            ("abbacdcxyzzy", False),
            ("racecarabbalevel", True),
            ("abacabaz", False),
            ("zabacaba", False),
            ("abcabc", False),
            ("abababab", False),
            ("qwertyuiop", False),
            ("noonxmadam", True),
            ("bbbabbb", True),
            ("bbaabaaaba", True),
            ("bbaababaaaaaa", True),
        ],
    )
    def test_check_partitioning(self, s: str, expected: bool):
        result = run_check_partitioning(Solution, s)
        assert_check_partitioning(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 2000, True, id="all-a"),
            pytest.param("ab" * 1000, False, id="alternating"),
            pytest.param("a" * 999 + "bc" + "a" * 999, False, id="two-letters-in-middle"),
            pytest.param("a" * 1998 + "bc", True, id="two-letters-at-end"),
            pytest.param("abc" * 666 + "ab", False, id="period-three"),
            pytest.param("z" * 700 + "xy" + "y" * 600 + "x" + "w" * 697, True, id="three-blocks"),
        ],
    )
    def test_check_partitioning_near_limits(self, s: str, expected: bool):
        result = run_check_partitioning(Solution, s)
        assert_check_partitioning(result, expected)
