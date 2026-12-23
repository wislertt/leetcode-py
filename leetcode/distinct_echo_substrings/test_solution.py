import pytest

from leetcode_py import logged_test

from .helpers import assert_distinct_echo_substrings, run_distinct_echo_substrings
from .solution import Solution


class TestDistinctEchoSubstrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, expected",
        [
            ("abcabcabc", 3),
            ("leetcodeleetcode", 2),
            ("a", 0),
            ("aa", 1),
            ("ab", 0),
            ("aaaa", 2),
            ("abab", 1),
            ("aabb", 2),
            ("abcd", 0),
            ("abaaba", 2),
            ("mississippi", 4),
            ("zzzzzzz", 3),
            ("aaaaabababaa", 4),
            ("aabaaabbbbbbabbbbbaa", 5),
            ("aaaaaacbcbccccbcccbaababbcbaab", 11),
            ("aaabbbbbabbbbbabbabababbbabbabaabbaaabbaaabbaaabaa", 17),
            ("yyyyyxzxzzyxxyxxyyxxzyyzyxxzyxyzyxxyzxyyyyxyxxzxzzxxxyxxyxxx", 9),
        ],
    )
    def test_distinct_echo_substrings(self, text: str, expected: int):
        result = run_distinct_echo_substrings(Solution, text)
        assert_distinct_echo_substrings(result, expected)

    @pytest.mark.parametrize(
        "text, expected",
        [
            pytest.param("a" * 2000, 1000, id="all-a"),
            pytest.param("ab" * 1000, 999, id="alternating-ab"),
            pytest.param(("abcdefghijklmnopqrstuvwxyz" * 77)[:2000], 987, id="cycled-alphabet"),
            pytest.param(
                "".join("ab"[bin(i).count("1") % 2] for i in range(2000)), 33, id="thue-morse"
            ),
            pytest.param("a" * 999 + "b" + "a" * 1000, 500, id="one-b-in-the-middle"),
        ],
    )
    def test_distinct_echo_substrings_near_limits(self, text: str, expected: int):
        result = run_distinct_echo_substrings(Solution, text)
        assert_distinct_echo_substrings(result, expected)
