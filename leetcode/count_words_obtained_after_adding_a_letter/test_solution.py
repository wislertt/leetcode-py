import pytest

from leetcode_py import logged_test

from .helpers import assert_word_count, run_word_count
from .solution import Solution


class TestCountWordsObtainedAfterAddingALetter:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "start_words, target_words, expected",
        [
            (["ant", "act", "tack"], ["tack", "act", "acti"], 2),
            (["ab", "a"], ["abc", "abcd"], 1),
            (["a"], ["a"], 0),
            (["a"], ["ab"], 1),
            (["b"], ["ac"], 0),
            (["ab"], ["cd"], 0),
            (["abc"], ["ab"], 0),
            (["q"], ["pq", "qp", "pq"], 3),
            (["ab", "ab", "ba"], ["cab"], 1),
            (["abc", "def"], ["abcg", "defg", "abde", "abcde"], 2),
            (["abcdefghijklmnopqrstuvwxy"], ["zyxwvutsrqponmlkjihgfedcba"], 1),
            (["abcdefghijklmnopqrstuvwxyz"], ["abcdefghijklmnopqrstuvwxyz"], 0),
            (["z", "y", "x"], ["xy", "yz", "zx", "wv"], 3),
            (["abc", "c", "dc", "bec"], ["bec", "bec", "bacd", "bcea"], 2),
            (["ebc", "b", "d", "edb", "de", "ea"], ["deb", "daec", "edb", "dce", "dbae", "db"], 5),
            (
                ["aed", "ebc", "cab", "b", "b", "a", "c", "b"],
                ["dbec", "abe", "dbc", "bacd", "dce", "dec", "dcb", "dcb"],
                2,
            ),
        ],
    )
    def test_word_count(self, start_words: list[str], target_words: list[str], expected: int):
        result = run_word_count(Solution, start_words, target_words)
        assert_word_count(result, expected)

    @pytest.mark.parametrize(
        "start_words, target_words, expected",
        [
            (["a"] * 50000, ["ba"] * 50000, 50000),
            (["a"] * 50000, ["bc"] * 50000, 0),
            (["abcdefghijklmnopqrstuvwxy"] * 50000, ["abcdefghijklmnopqrstuvwxyz"] * 50000, 50000),
        ],
    )
    def test_word_count_near_limits(
        self, start_words: list[str], target_words: list[str], expected: int
    ):
        result = run_word_count(Solution, start_words, target_words)
        assert_word_count(result, expected)
