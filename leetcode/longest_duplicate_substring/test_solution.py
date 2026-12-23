import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_dup_substring, run_longest_dup_substring
from .solution import Solution


class TestLongestDuplicateSubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("banana", "ana"),
            ("abcd", ""),
            ("aa", "a"),
            ("ab", ""),
            ("aba", "a"),
            ("aaaaa", "aaaa"),
            ("abcabc", "abc"),
            ("abab", "ab"),
            ("mississippi", "issi"),
            ("abcdefghijklmnopqrstuvwxyz", ""),
            ("abcdefghijklmnopqrstuvwxyza", "a"),
            ("zxyabcdqabcdw", "abcd"),
            ("aabbaabb", "aabb"),
            ("aabbccdd", "a"),
            ("leetcodeleetcode", "leetcode"),
            (
                "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
                "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
            ),
            ("abbbaaaaabaa", "aaaa"),
            ("baabbbabbaaaaababaababbbabbabaabaaaaaabb", "abbbabba"),
            ("ccbbcccccccabcabacbbbacaabcabb", "cccccc"),
            ("aabdcdccbcbcbdadbaacaacccabcdcdaaaddacbacdddcdbddd", "cbcb"),
            ("zkbdsdokwxghmobyftuglyftmewxjoorbxrgipfscccmkrchmxqlrsvufiya", "yft"),
        ],
    )
    def test_longest_dup_substring(self, s: str, expected: str):
        result = run_longest_dup_substring(Solution, s)
        assert_longest_dup_substring(result, s, expected)
