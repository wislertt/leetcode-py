import pytest

from leetcode_py import logged_test

from .helpers import assert_is_prefix_string, run_is_prefix_string
from .solution import Solution


class TestCheckIfStringIsAPrefixOfArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, words, expected",
        [
            ("iloveleetcode", ["i", "love", "leetcode", "apples"], True),
            ("iloveleetcode", ["apples", "i", "love", "leetcode"], False),
            ("a", ["a"], True),
            ("a", ["b"], False),
            ("a", ["aa"], False),
            ("abc", ["ab"], False),
            ("ab", ["abc"], False),
            ("abc", ["a", "b", "c"], True),
            ("abc", ["a", "b", "c", "d"], True),
            ("ab", ["a", "bc"], False),
            ("aaaa", ["aa", "aa", "aa"], True),
            ("aaa", ["aa", "aa"], False),
            ("abab", ["ab", "ab"], True),
            ("ccc", ["c", "cc"], True),
            ("applebanana", ["apple", "banana"], True),
            ("banana", ["ban", "ana", "na"], True),
            ("aab", ["aab", "a", "b", "bbb"], True),
            ("ab", ["a", "b", "aa", "ba"], True),
            ("baaaaa", ["ba", "a", "a", "aaa"], False),
            ("aabaaaabb", ["aab", "a", "aa", "abb"], True),
            ("baaabbbba", ["ba", "aab", "b", "bba"], True),
            ("bb", ["bb", "b", "ba", "ab"], True),
        ],
    )
    def test_is_prefix_string(self, s: str, words: list[str], expected: bool):
        result = run_is_prefix_string(Solution, s, words)
        assert_is_prefix_string(result, expected)

    @pytest.mark.parametrize(
        "s, words, expected",
        [
            ("a" * 1000, ["a" * 20] * 50, True),
            ("a" * 1000, ["a" * 20] * 49, False),
            ("a" * 999 + "b", ["a" * 20] * 100, False),
            ("a" * 100, ["a"] * 100, True),
        ],
    )
    def test_is_prefix_string_near_limits(self, s: str, words: list[str], expected: bool):
        result = run_is_prefix_string(Solution, s, words)
        assert_is_prefix_string(result, expected)
