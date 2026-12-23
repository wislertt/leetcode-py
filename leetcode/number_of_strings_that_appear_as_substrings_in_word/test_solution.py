import pytest

from leetcode_py import logged_test

from .helpers import assert_num_of_strings, run_num_of_strings
from .solution import Solution


class TestNumberOfStringsThatAppearAsSubstringsInWord:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "patterns, word, expected",
        [
            (["a", "abc", "bc", "d"], "abc", 3),
            (["a", "b", "c"], "aaaaabbbbb", 2),
            (["a", "a", "a"], "ab", 3),
            (["a"], "a", 1),
            (["b"], "a", 0),
            (["ab"], "a", 0),
            (["ab", "ba", "aba", "bab"], "abab", 4),
            (["ac", "ca"], "abc", 0),
            (["abc", "cba", "ab", "bc", "ac"], "abc", 3),
            (["z", "zz", "zzz", "zzzz"], "zzz", 3),
            (["leet", "code", "tc", "et", "coed"], "leetcode", 4),
            (["aaa", "bbbb", "b", "b", "bbaa", "bb"], "bba", 3),
            (["b", "ab"], "bbaabbaa", 2),
            (["abab", "baab"], "aba", 0),
            (["abb", "a", "ba", "baa"], "aab", 1),
        ],
    )
    def test_num_of_strings(self, patterns: list[str], word: str, expected: int):
        result = run_num_of_strings(Solution, patterns, word)
        assert_num_of_strings(result, expected)

    @pytest.mark.parametrize(
        "patterns, word, expected",
        [
            pytest.param(["a" * 100] * 100, "a" * 100, 100, id="all-match"),
            pytest.param(["a" * 99 + "b"] * 100, "a" * 100, 0, id="none-match"),
            pytest.param(["a" * k for k in range(1, 101)], "a" * 50, 50, id="half-match"),
        ],
    )
    def test_num_of_strings_near_limits(self, patterns: list[str], word: str, expected: int):
        result = run_num_of_strings(Solution, patterns, word)
        assert_num_of_strings(result, expected)
