import pytest

from leetcode_py import logged_test

from .helpers import assert_max_rep_opt1, run_max_rep_opt1
from .solution import Solution


class TestSwapForLongestRepeatedCharacterSubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, expected",
        [
            ("ababa", 3),
            ("aaabaaa", 6),
            ("aaaaa", 5),
            ("bbaababbba", 5),
            ("bbabbbbbaaba", 8),
            ("abaaaaabbbbbaa", 7),
            ("a", 1),
            ("ab", 1),
            ("aa", 2),
            ("aba", 2),
            ("abcdef", 1),
            ("abcdefa", 2),
            ("aabaaba", 5),
            ("aaabbaaa", 4),
            ("aabcaa", 3),
            ("baaab", 3),
            ("aaabaaaca", 7),
            ("abacada", 3),
            ("aabbcc", 2),
            ("zzzyzzzxzzzz", 8),
            ("abcdefghijklmnopqrstuvwxyz", 1),
            ("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", 70),
            ("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaabaaaaaaaaaaaaaaaaaaaaaaaaaaaaaacca", 61),
            ("ababababababababababababababababababababababababababababababababababab", 3),
            ("baaaabbbbaaaabb", 5),
            ("aabbcabbaacabbbaaacbbbacc", 4),
            ("aaaaaaaaaaaabaabaaaaabaaaabababaababaaaa", 15),
            ("aaazbzzaaaaaabbaaazaazaabzazbazzbabzaaaaaabaaaazzzzaaaaabbbb", 11),
        ],
    )
    def test_max_rep_opt1(self, text: str, expected: int):
        result = run_max_rep_opt1(Solution, text)
        assert_max_rep_opt1(result, expected)
