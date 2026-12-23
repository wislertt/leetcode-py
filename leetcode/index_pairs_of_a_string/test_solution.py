import pytest

from leetcode_py import logged_test

from .helpers import assert_index_pairs, run_index_pairs
from .solution import Solution


class TestIndexPairsOfAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, words, expected",
        [
            (
                "thestoryofleetcodeandme",
                ["story", "fleet", "leetcode"],
                [[3, 7], [9, 13], [10, 17]],
            ),
            ("ababa", ["aba", "ab"], [[0, 1], [0, 2], [2, 3], [2, 4]]),
            ("a", ["a"], [[0, 0]]),
            ("a", ["b"], []),
            ("a", ["aa", "aaa"], []),
            (
                "aaaa",
                ["a", "aa", "aaa", "aaaa"],
                [[0, 0], [0, 1], [0, 2], [0, 3], [1, 1], [1, 2], [1, 3], [2, 2], [2, 3], [3, 3]],
            ),
            (
                "abcde",
                ["cde", "bcd", "abc", "abcde", "e"],
                [[0, 2], [0, 4], [1, 3], [2, 4], [4, 4]],
            ),
            ("abcdef", ["abd", "bce", "fg", "efg"], []),
            (
                "mississippi",
                ["issi", "ss", "i", "ippi", "miss"],
                [[0, 3], [1, 1], [1, 4], [2, 3], [4, 4], [4, 7], [5, 6], [7, 7], [7, 10], [10, 10]],
            ),
            ("banana", ["ana", "nan", "banana", "bananas"], [[0, 5], [1, 3], [2, 4], [3, 5]]),
            (
                "xyzxyz",
                ["z", "zx", "xyz", "yzxy"],
                [[0, 2], [1, 4], [2, 2], [2, 3], [3, 5], [5, 5]],
            ),
            (
                "abcabcabc",
                ["c", "bc", "abc", "cab"],
                [
                    [0, 2],
                    [1, 2],
                    [2, 2],
                    [2, 4],
                    [3, 5],
                    [4, 5],
                    [5, 5],
                    [5, 7],
                    [6, 8],
                    [7, 8],
                    [8, 8],
                ],
            ),
            (
                "abcdefghijklmnopqrst",
                [
                    "t",
                    "s",
                    "r",
                    "q",
                    "p",
                    "o",
                    "n",
                    "m",
                    "l",
                    "k",
                    "j",
                    "i",
                    "h",
                    "g",
                    "f",
                    "e",
                    "d",
                    "c",
                    "b",
                    "a",
                ],
                [
                    [0, 0],
                    [1, 1],
                    [2, 2],
                    [3, 3],
                    [4, 4],
                    [5, 5],
                    [6, 6],
                    [7, 7],
                    [8, 8],
                    [9, 9],
                    [10, 10],
                    [11, 11],
                    [12, 12],
                    [13, 13],
                    [14, 14],
                    [15, 15],
                    [16, 16],
                    [17, 17],
                    [18, 18],
                    [19, 19],
                ],
            ),
            (
                "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab"
                "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab",
                ["aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab", "ba", "bb"],
                [[0, 49], [49, 50], [50, 99]],
            ),
            (
                "cabacaabcaba",
                ["aba", "ba", "bc", "baca"],
                [[1, 3], [2, 3], [2, 5], [7, 8], [9, 11], [10, 11]],
            ),
            ("bbbcabcaaabbabaacc", ["bcca", "cac", "bac", "aac"], [[14, 16]]),
            (
                "acbbbcbaacbcaabbbcababbca",
                ["aaab", "aaca", "ab", "bcc", "caac", "baab", "aba", "cb"],
                [[1, 2], [5, 6], [9, 10], [13, 14], [18, 19], [18, 20], [20, 21]],
            ),
        ],
    )
    def test_index_pairs(self, text: str, words: list[str], expected: list[list[int]]):
        result = run_index_pairs(Solution, text, words)
        assert_index_pairs(result, expected)
