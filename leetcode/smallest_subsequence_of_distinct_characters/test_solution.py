import pytest

from leetcode_py import logged_test

from .helpers import assert_smallest_subsequence, run_smallest_subsequence
from .solution import Solution


class TestSmallestSubsequenceOfDistinctCharacters:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("bcabc", "abc"),
            ("cbacdcbc", "acdb"),
            ("a", "a"),
            ("z", "z"),
            ("aaaa", "a"),
            ("ab", "ab"),
            ("ba", "ba"),
            ("abab", "ab"),
            ("leetcode", "letcod"),
            ("cba", "cba"),
            ("abcabc", "abc"),
            ("cbaabc", "abc"),
            ("ecbacdcbc", "eacdb"),
            ("bbcaac", "bac"),
            ("zabz", "abz"),
            ("cdadabcc", "adbc"),
            ("abacbdc", "abcd"),
            ("mississippi", "misp"),
            ("thequickbrownfoxjumpsoverthelazydog", "eqickbownfxjumpsvrthlazydg"),
            ("abcdefghijklmnopqrstuvwxyz", "abcdefghijklmnopqrstuvwxyz"),
            ("zyxwvutsrqponmlkjihgfedcba", "zyxwvutsrqponmlkjihgfedcba"),
            ("zyxwvutsrqponmlkjihgfedcbaabcdefghijklmnopqrstuvwxyz", "abcdefghijklmnopqrstuvwxyz"),
            ("abcdefghijklmnopqrstuvwxyzzyxwvutsrqponmlkjihgfedcba", "abcdefghijklmnopqrstuvwxyz"),
            ("acdgeefegege", "acdefg"),
            ("aggafgdbbaafddehfhgd", "abdefhg"),
            (
                "xtycmimgqtrpvjnlqswemhtqhxhtndgcwfnizbscougslphrwdbdochajyvkvdjnqtpzvd",
                "cemhqxdfibougslprwajykntzv",
            ),
        ],
    )
    def test_smallest_subsequence(self, s: str, expected: str):
        result = run_smallest_subsequence(Solution, s)
        assert_smallest_subsequence(result, expected)
