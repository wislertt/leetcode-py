import pytest

from leetcode_py import logged_test

from .helpers import assert_make_fancy_string, run_make_fancy_string
from .solution import Solution


class TestDeleteCharactersToMakeFancyString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("leeetcode", "leetcode"),
            ("aaabaaaa", "aabaa"),
            ("aab", "aab"),
            ("a", "a"),
            ("aa", "aa"),
            ("aaa", "aa"),
            ("zzzzzzzzzz", "zz"),
            ("abcdefg", "abcdefg"),
            ("aabbcc", "aabbcc"),
            ("aaabbbccc", "aabbcc"),
            ("aabaabaa", "aabaabaa"),
            ("abbbbbbba", "abba"),
            ("aaaaabaaaaa", "aabaa"),
            ("xyzzz", "xyzz"),
            ("babababa", "babababa"),
            ("abbabababbaabaa", "abbabababbaabaa"),
            ("ababaababbbbababaabbbbaa", "ababaababbababaabbaa"),
        ],
    )
    def test_make_fancy_string(self, s: str, expected: str):
        result = run_make_fancy_string(Solution, s)
        assert_make_fancy_string(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 100000, "aa", id="all-a"),
            pytest.param("ab" * 50000, "ab" * 50000, id="alternating"),
            pytest.param("aaab" * 25000, "aab" * 25000, id="triples"),
        ],
    )
    def test_make_fancy_string_near_limits(self, s: str, expected: str):
        result = run_make_fancy_string(Solution, s)
        assert_make_fancy_string(result, expected)
