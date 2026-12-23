import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_repeating, run_longest_repeating
from .solution import Solution


class TestLongestSubstringOfOneRepeatingCharacter:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, query_characters, query_indices, expected",
        [
            ("babacc", "bcb", [1, 3, 3], [3, 3, 4]),
            ("abyzz", "aa", [2, 1], [2, 3]),
            ("a", "b", [0], [1]),
            ("aaaaa", "b", [2], [2]),
            ("aabaa", "a", [2], [5]),
            ("aaaaa", "aaa", [0, 2, 4], [5, 5, 5]),
            ("abcde", "aaaa", [1, 2, 3, 4], [2, 3, 4, 5]),
            ("zzzzzz", "abc", [0, 5, 3], [5, 4, 2]),
            ("abababa", "aaa", [1, 5, 3], [3, 3, 7]),
            ("abc", "zzz", [1, 1, 1], [1, 1, 1]),
            ("bb", "abab", [1, 1, 0, 1], [1, 2, 1, 1]),
            ("aabbaab", "bbbbabaa", [3, 3, 2, 4, 0, 4, 4, 5], [2, 2, 2, 3, 3, 3, 2, 2]),
            ("bbcabbcb", "caccaccb", [7, 0, 0, 5, 2, 6, 7, 5], [2, 2, 2, 3, 3, 3, 3, 2]),
            (
                "bbbbaababbbba",
                "abbaaaabab",
                [0, 12, 8, 11, 2, 6, 10, 10, 6, 5],
                [4, 5, 5, 3, 3, 4, 4, 4, 4, 3],
            ),
            (
                "caabbbbccaaaaaaac",
                "bbabbcaabc",
                [14, 15, 15, 14, 4, 14, 15, 16, 2, 9],
                [5, 5, 5, 5, 5, 5, 5, 5, 5, 5],
            ),
        ],
    )
    def test_longest_repeating(
        self, s: str, query_characters: str, query_indices: list[int], expected: list[int]
    ):
        result = run_longest_repeating(Solution, s, query_characters, query_indices)
        assert_longest_repeating(result, expected)

    @pytest.mark.parametrize(
        "s, query_characters, query_indices, expected",
        [
            ("a" * 100000, "a" * 100000, list(range(100000)), [100000] * 100000),
            ("ab" * 50000, "a" * 50000, list(range(1, 100000, 2)), [*range(3, 100000, 2), 100000]),
            ("a" * 100000, "bab", [50000, 50000, 99999], [50000, 100000, 99999]),
        ],
    )
    def test_longest_repeating_near_limits(
        self, s: str, query_characters: str, query_indices: list[int], expected: list[int]
    ):
        result = run_longest_repeating(Solution, s, query_characters, query_indices)
        assert_longest_repeating(result, expected)
