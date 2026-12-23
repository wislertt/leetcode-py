import pytest

from leetcode_py import logged_test

from .helpers import assert_is_valid, run_is_valid
from .solution import Solution


class TestCheckIfWordIsValidAfterSubstitutions:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("aabcbc", True),
            ("abcabcababcc", True),
            ("abccba", False),
            ("a", False),
            ("c", False),
            ("ab", False),
            ("abc", True),
            ("cba", False),
            ("cab", False),
            ("bca", False),
            ("aaa", False),
            ("aabbcc", False),
            ("abcabc", True),
            ("ababcc", True),
            ("abacbc", False),
            ("aaabcbcbc", True),
            ("abcabcab", False),
            ("abcc", False),
            ("aabc", False),
            ("ababababcccc", True),
            ("aabcbababcabccc", True),
            ("aabcbabbacabccc", False),
            ("aabcbcababccababccaabcbc", True),
            ("aabcbcababccbaabccaabcbc", False),
            ("aabcabcbababccabccababcabcabccabcabc", True),
            ("aabcabcbababccabccbaabcabcabccabcabc", False),
        ],
    )
    def test_is_valid(self, s: str, expected: bool):
        result = run_is_valid(Solution, s)
        assert_is_valid(result, expected)
