import pytest

from leetcode_py import logged_test

from .helpers import assert_num_smaller_by_frequency, run_num_smaller_by_frequency
from .solution import Solution


class TestCompareStringsByFrequencyOfTheSmallestCharacter:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "queries, words, expected",
        [
            (["cbd"], ["zaaaz"], [1]),
            (["bbb", "cc"], ["a", "aa", "aaa", "aaaa"], [1, 2]),
            (["a"], ["a"], [0]),
            (["a"], ["zz"], [1]),
            (["zz"], ["a"], [0]),
            (["dcce"], ["dcce", "ccc", "abbb"], [1]),
            (["aaaaaaaaaa"], ["aaaaaaaaaa", "bbbbbbbbbb"], [0]),
            (["abcdefghij"], ["aaaaaaaaaa", "jihgfedcba", "zzzzzzzzzz"], [2]),
            (["bbb", "b", "bbb", "b"], ["cc", "cc", "cccc"], [1, 3, 1, 3]),
            (["aaaa", "aaa", "aa", "a"], ["zzzz", "zzz", "zz", "z"], [0, 1, 2, 3]),
            (["bba", "abb", "bab"], ["aab", "azzzzzzzzz"], [1, 1, 1]),
            (
                ["a" * n for n in range(1, 11)],
                ["z" * n for n in range(10, 0, -1)],
                [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
            ),
            (
                ["abcdefghij", "aaaaaaaaaa"] * 1000,
                ["zzzzzzzzzz", "azzzzzzzzz"] * 1000,
                [1000, 0] * 1000,
            ),
            (["a", "bbbc", "cbbb"], ["bccbaca", "bc", "bcbcbcaacb"], [2, 0, 0]),
            (
                ["abccb", "ccabccbca", "aabccb", "abba", "bcbbbbac"],
                ["cbcabc", "cccaccabcb", "cbba", "aacba", "cc"],
                [3, 1, 1, 1, 3],
            ),
            (
                ["acbbc", "acaacabc", "acaacbba", "bb", "baa", "caabb"],
                ["bcaabbcac", "abbaccc", "cc", "bcacc", "bacaaccca", "a"],
                [4, 0, 0, 2, 2, 2],
            ),
        ],
    )
    def test_num_smaller_by_frequency(
        self, queries: list[str], words: list[str], expected: list[int]
    ):
        result = run_num_smaller_by_frequency(Solution, queries, words)
        assert_num_smaller_by_frequency(result, expected)
