import pytest

from leetcode_py import logged_test

from .helpers import assert_find_num_of_valid_words, run_find_num_of_valid_words
from .solution import Solution


class TestNumberOfValidWordsForEachPuzzle:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "words, puzzles, expected",
        [
            (
                ["aaaa", "asas", "able", "ability", "actt", "actor", "access"],
                ["aboveyz", "abrodyz", "abslute", "absoryz", "actresz", "gaswxyz"],
                [1, 1, 3, 2, 4, 0],
            ),
            (
                ["apple", "pleas", "please"],
                ["aelwxyz", "aelpxyz", "aelpsxy", "saelpxy", "xaelpsy"],
                [0, 1, 3, 2, 0],
            ),
            (["faced", "cabbage", "baggage", "beefed", "based"], ["abcdefg"], [3]),
            (["aaaa"], ["abcdefg"], [1]),
            (["aaaa"], ["bacdefg"], [0]),
            (["zzzz"], ["zyxwvut", "tuvwxyz", "abcdefg"], [1, 0, 0]),
            (["abcdefg"], ["abcdefg", "gfedcba", "abcdefh"], [1, 1, 0]),
            (["abcdefgh", "hgfedcba"], ["abcdefg", "hgfedcb"], [0, 0]),
            (["abca", "bcab", "cabc", "aabbcc"], ["abcxyzw", "cbaxyzw", "xabcyzw"], [4, 4, 0]),
            (["noon", "noon", "noon", "moon"], ["nomabcd", "mnoabcd", "onabcde"], [4, 1, 3]),
            (["test", "sett", "tset"], ["tesabcd", "stealin"], [3, 3]),
            (
                ["cbcfeac", "aabb", "abbab", "cbcccaa", "efebaf", "ccdf", "egbda", "abbb"],
                ["bdgahce", "ahcdegf", "efcbhgd", "bgafchd"],
                [5, 0, 0, 4],
            ),
            (
                ["eaeeeei", "aenein", "eieeeei", "eaaisi", "aiiei", "naaai", "eaeea", "senaa"],
                ["rnsltie", "lirsent", "aslrtin", "telnisr", "tlsanri"],
                [0, 0, 1, 0, 0],
            ),
            (
                ["wvwxxxv", "vwwxvxx", "vxxv", "vvwwvvw", "vwvvwvw", "cazby", "vyvxwx"],
                ["ycaxvzw", "xcbwyav", "cbvazxy", "xwybczv", "xbcyvaw", "zbycawx"],
                [1, 4, 1, 4, 4, 1],
            ),
            (
                ["a" * 50, "ab" * 25, "abcdefg" * 7, "abcdefgh" * 6],
                ["abcdefg", "bacdefg", "habcdef"],
                [3, 2, 0],
            ),
        ],
    )
    def test_find_num_of_valid_words(
        self, words: list[str], puzzles: list[str], expected: list[int]
    ):
        result = run_find_num_of_valid_words(Solution, words, puzzles)
        assert_find_num_of_valid_words(result, expected)

    @pytest.mark.parametrize(
        "words, puzzles, expected",
        [
            (["aaaa"] * 100000, ["abcdefg", "bacdefg"] * 5000, [100000, 0] * 5000),
            (
                [
                    chr(97 + i % 26)
                    + chr(97 + i // 26 % 26)
                    + chr(97 + i // 676 % 26)
                    + chr(97 + i // 17576)
                    for i in range(100000)
                ],
                ["abcdefg", "gfedcba", "eaxtrsn", "zyxwvut"] * 2500,
                [978, 762, 470, 0] * 2500,
            ),
        ],
    )
    def test_find_num_of_valid_words_near_limits(
        self, words: list[str], puzzles: list[str], expected: list[int]
    ):
        result = run_find_num_of_valid_words(Solution, words, puzzles)
        assert_find_num_of_valid_words(result, expected)
