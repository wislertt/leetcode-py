import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_word, run_longest_word
from .solution import Solution


class TestLongestWordWithAllPrefixes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "words, expected",
        [
            (["k", "ki", "kir", "kira", "kiran"], "kiran"),
            (["a", "banana", "app", "appl", "ap", "apply", "apple"], "apple"),
            (["abc", "bc", "ab", "qwe"], ""),
            (["a"], "a"),
            (["ab"], ""),
            (["z", "y", "x"], "x"),
            (["b", "a", "b", "a"], "a"),
            (["abc", "ab", "a"], "abc"),
            (["a", "ab", "abc", "b", "bc", "bcd", "bcde", "bcdef"], "bcdef"),
            (["a", "ab", "abcd", "abcde"], "ab"),
            (["m", "mo", "moc", "moch", "mocha", "l", "la", "lat", "latt", "latte"], "latte"),
            (["t", "ti", "tig", "tige", "tiger", "tigers", "te", "tea"], "tigers"),
            (["baa", "bab", "b", "bb", "aba", "baa", "bb", "bab"], "bb"),
            (
                [
                    "a",
                    "aaba",
                    "baa",
                    "bbaaa",
                    "baba",
                    "abab",
                    "aabbb",
                    "ab",
                    "aa",
                    "bbab",
                    "bb",
                    "a",
                    "bbbb",
                    "aabbb",
                    "aaa",
                ],
                "aaa",
            ),
            (
                [
                    "baa",
                    "abac",
                    "b",
                    "bba",
                    "cbbc",
                    "cc",
                    "aba",
                    "c",
                    "c",
                    "b",
                    "cccc",
                    "bb",
                    "aab",
                    "cb",
                    "a",
                    "bbcb",
                    "ccba",
                    "baa",
                    "ac",
                    "cc",
                    "b",
                    "bcaa",
                    "aaa",
                    "ba",
                    "a",
                    "caa",
                    "c",
                    "ca",
                    "bb",
                    "a",
                ],
                "baa",
            ),
        ],
    )
    def test_longest_word(self, words: list[str], expected: str):
        result = run_longest_word(Solution, words)
        assert_longest_word(result, expected)

    @pytest.mark.parametrize(
        "words, expected",
        [
            pytest.param(["a" * i for i in range(1, 447)], "a" * 446, id="single-chain"),
            pytest.param(["a" * i for i in range(446, 0, -1)], "a" * 446, id="reversed-chain"),
            pytest.param([c * i for c in "ba" for i in range(1, 316)], "a" * 315, id="tied-chains"),
            pytest.param(["z" * 100000], "", id="one-long-word"),
            pytest.param(["b"] * 50000 + ["a"] * 50000, "a", id="many-duplicates"),
        ],
    )
    def test_longest_word_near_limits(self, words: list[str], expected: str):
        result = run_longest_word(Solution, words)
        assert_longest_word(result, expected)
