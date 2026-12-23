import pytest

from leetcode_py import logged_test

from .helpers import assert_most_words_found, run_most_words_found
from .solution import Solution


class TestMaximumNumberOfWordsFoundInSentences:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "sentences, expected",
        [
            (
                ["alice and bob love leetcode", "i think so too", "this is great thanks very much"],
                6,
            ),
            (["please wait", "continue to fight", "continue to win"], 3),
            (["a"], 1),
            (["hello"], 1),
            (["a b c d e"], 5),
            (["one", "two", "three"], 1),
            (["same words here", "same words here"], 3),
            (["a b c d", "a b c", "a b", "a"], 4),
            (["a", "a b", "a b c", "a b c d"], 4),
            (["short", "a much longer sentence sits in the middle", "tiny one"], 8),
            (["supercalifragilisticexpialidocious", "a b"], 2),
            (["z z z z z z z z", "abcdefghij klmnopqrst"], 8),
            (["byxc b", "acb bz"], 2),
            (["c bzba y", "aa b za byy zax"], 5),
            (
                [
                    "xb z y c c",
                    "cxxz yzb yb ayba cb bc",
                    "zzyz za bax xxyy zay cb",
                    "zbyx a yzz cz bx",
                ],
                6,
            ),
            (["yc xccz cccc ca", "aa b ybx aycx", "xb ycaa aczy xcaa", "ax aa"], 4),
        ],
    )
    def test_most_words_found(self, sentences: list[str], expected: int):
        result = run_most_words_found(Solution, sentences)
        assert_most_words_found(result, expected)

    @pytest.mark.parametrize(
        "sentences, expected",
        [
            ([" ".join(["a"] * 50)] * 100, 50),
            (["a" * 100] * 100, 1),
            (["a"] * 99 + [" ".join(["b"] * 50)], 50),
        ],
    )
    def test_most_words_found_near_limits(self, sentences: list[str], expected: int):
        result = run_most_words_found(Solution, sentences)
        assert_most_words_found(result, expected)
