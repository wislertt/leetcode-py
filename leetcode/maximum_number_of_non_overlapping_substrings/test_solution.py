import pytest

from leetcode_py import logged_test

from .helpers import assert_max_num_of_substrings, run_max_num_of_substrings
from .solution import Solution


class TestMaximumNumberOfNonOverlappingSubstrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("adefaddaccc", ["e", "f", "ccc"]),
            ("abbaccd", ["d", "bb", "cc"]),
            ("a", ["a"]),
            ("ab", ["a", "b"]),
            ("aaaa", ["aaaa"]),
            ("abab", ["abab"]),
            ("abcabc", ["abcabc"]),
            ("abccba", ["cc"]),
            ("aabbcc", ["aa", "bb", "cc"]),
            ("abcdefg", ["a", "b", "c", "d", "e", "f", "g"]),
            ("abacaba", ["c"]),
            ("cabcccbaa", ["cabcccbaa"]),
            ("zyxxyzq", ["xx", "q"]),
            ("baaaccbc", ["aaa"]),
            ("acadaabdbb", ["c"]),
            ("bebaedcaabdd", ["c"]),
            ("aaababafbdfdee", ["aaababafbdfd", "ee"]),
        ],
    )
    def test_max_num_of_substrings(self, s: str, expected: list[str]):
        result = run_max_num_of_substrings(Solution, s)
        assert_max_num_of_substrings(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 100000, ["a" * 100000], id="all-a"),
            pytest.param(
                "".join(c * 3846 for c in "abcdefghijklmnopqrstuvwxyz"),
                [c * 3846 for c in "abcdefghijklmnopqrstuvwxyz"],
                id="blocks",
            ),
            pytest.param("ab" * 50000, ["ab" * 50000], id="alternating"),
        ],
    )
    def test_max_num_of_substrings_near_limits(self, s: str, expected: list[str]):
        result = run_max_num_of_substrings(Solution, s)
        assert_max_num_of_substrings(result, expected)
