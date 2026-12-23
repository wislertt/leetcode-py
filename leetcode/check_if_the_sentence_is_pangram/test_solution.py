import pytest

from leetcode_py import logged_test

from .helpers import assert_check_if_pangram, run_check_if_pangram
from .solution import Solution


class TestCheckIfTheSentenceIsPangram:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "sentence, expected",
        [
            ("thequickbrownfoxjumpsoverthelazydog", True),
            ("leetcode", False),
            ("a", False),
            ("z", False),
            ("abcdefghijklmnopqrstuvwxyz", True),
            ("zyxwvutsrqponmlkjihgfedcba", True),
            ("abcdefghijklmnopqrstuvwxy", False),
            ("bcdefghijklmnopqrstuvwxyz", False),
            ("abcdefghijklnopqrstuvwxyz", False),
            ("aaaaaaaaaaaaaaaaaaaaaaaaaa", False),
            ("aaabcdefghijklmnopqrstuvwxyzzz", True),
            ("packmyboxwithfivedozenliquorjugs", True),
            ("sphinxofblackquartzjudgemyvow", True),
            ("howvexinglyquickdaftzebrasjump", True),
            ("abcdefghijklmabcdefghijklmabcdefghijklm", False),
        ],
    )
    def test_check_if_pangram(self, sentence: str, expected: bool):
        result = run_check_if_pangram(Solution, sentence)
        assert_check_if_pangram(result, expected)

    @pytest.mark.parametrize(
        "sentence, expected",
        [
            pytest.param("a" * 1000, False, id="all-a"),
            pytest.param("a" * 974 + "abcdefghijklmnopqrstuvwxyz", True, id="letters-at-end"),
            pytest.param("abcdefghijklmnopqrstuvwxy" * 40, False, id="missing-z"),
        ],
    )
    def test_check_if_pangram_near_limits(self, sentence: str, expected: bool):
        result = run_check_if_pangram(Solution, sentence)
        assert_check_if_pangram(result, expected)
