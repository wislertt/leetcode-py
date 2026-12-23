import pytest

from leetcode_py import logged_test

from .helpers import assert_count_words, run_count_words
from .solution import Solution


class TestCountCommonWordsWithOneOccurrence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "words1, words2, expected",
        [
            (["leetcode", "is", "amazing", "as", "is"], ["amazing", "leetcode", "is"], 2),
            (["b", "bb", "bbb"], ["a", "aa", "aaa"], 0),
            (["a", "ab"], ["a", "a", "a", "ab"], 1),
            (["a"], ["a"], 1),
            (["a"], ["b"], 0),
            (["a", "a"], ["a"], 0),
            (["a"], ["a", "a"], 0),
            (["a", "a"], ["a", "a"], 0),
            (["a", "b", "c"], ["c", "b", "a"], 3),
            (["ab", "abc"], ["a", "abcd"], 0),
            (["zzzzzzzzzzzzzzzzzzzzzzzzzzzzzz", "y"], ["y", "zzzzzzzzzzzzzzzzzzzzzzzzzzzzzz"], 2),
            (["y", "y"], ["x", "x", "x"], 0),
            (["y", "y", "x", "yz", "z", "xy"], ["y", "x", "z"], 2),
            (["x", "z", "yz", "x", "yz"], ["xy", "yz"], 0),
            (["yz", "y", "yz", "z", "y", "x"], ["y", "x", "x", "yz", "yz", "xy"], 0),
            (["z", "xy", "x", "x"], ["y", "y"], 0),
        ],
    )
    def test_count_words(self, words1: list[str], words2: list[str], expected: int):
        result = run_count_words(Solution, words1, words2)
        assert_count_words(result, expected)

    @pytest.mark.parametrize(
        "words1, words2, expected",
        [
            (
                [f"{chr(97 + i // 26)}{chr(97 + i % 26)}" for i in range(676)],
                [f"{chr(97 + i // 26)}{chr(97 + i % 26)}" for i in range(676)],
                676,
            ),
            (["a"] * 1000, ["a"] * 1000, 0),
        ],
    )
    def test_count_words_near_limits(self, words1: list[str], words2: list[str], expected: int):
        result = run_count_words(Solution, words1, words2)
        assert_count_words(result, expected)
