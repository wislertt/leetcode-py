import pytest

from leetcode_py import logged_test

from .helpers import assert_check_string, run_check_string
from .solution import Solution


class TestCheckIfAllAsAppearsBeforeAllBs:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("aaabbb", True),
            ("abab", False),
            ("bbb", True),
            ("a", True),
            ("b", True),
            ("aaaa", True),
            ("ab", True),
            ("ba", False),
            ("aab", True),
            ("abb", True),
            ("aba", False),
            ("bab", False),
            ("bbbaaa", False),
            ("aaaaabaaaa", False),
            ("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbb", True),
            ("baaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", False),
        ],
    )
    def test_check_string(self, s: str, expected: bool):
        result = run_check_string(Solution, s)
        assert_check_string(result, expected)
