import pytest

from leetcode_py import logged_test

from .helpers import assert_min_moves_to_make_palindrome, run_min_moves_to_make_palindrome
from .solution import Solution


class TestMinimumNumberOfMovesToMakePalindrome:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("aabb", 2),
            ("letelt", 2),
            ("a", 0),
            ("aa", 0),
            ("aab", 1),
            ("baa", 1),
            ("abb", 1),
            ("racecar", 0),
            ("aaaa", 0),
            ("abab", 1),
            ("eggeekgbbeg", 7),
            ("skwhhaaunskegmdtutlgtteunmuuludii", 163),
            ("aabbccddeeffgg", 42),
            ("cddaadada", 7),
            ("bbceaebbcaabbcca", 18),
            ("cebbeeadabaabdcbbedaadbdb", 45),
        ],
    )
    def test_min_moves_to_make_palindrome(self, s: str, expected: int):
        result = run_min_moves_to_make_palindrome(Solution, s)
        assert_min_moves_to_make_palindrome(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 1000 + "b" * 1000, 500000, id="two-blocks"),
            pytest.param("ab" * 1000, 500, id="alternating"),
            pytest.param("z" * 2000, 0, id="all-z"),
            pytest.param("abcdefghijklmnopqrstuvwxy" * 40 * 2, 12000, id="repeated-alphabet"),
            pytest.param("a" + "b" * 1998, 999, id="odd-single-first"),
        ],
    )
    def test_min_moves_to_make_palindrome_near_limits(self, s: str, expected: int):
        result = run_min_moves_to_make_palindrome(Solution, s)
        assert_min_moves_to_make_palindrome(result, expected)
