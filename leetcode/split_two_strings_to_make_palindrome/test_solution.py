import pytest

from leetcode_py import logged_test

from .helpers import assert_check_palindrome_formation, run_check_palindrome_formation
from .solution import Solution


class TestSplitTwoStringsToMakePalindrome:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "a, b, expected",
        [
            ("x", "y", True),
            ("xbdef", "xecab", False),
            ("ulacfd", "jizalu", True),
            ("a", "a", True),
            ("ab", "cd", False),
            ("ab", "ca", True),
            ("abdef", "fecab", True),
            (
                "aejbaalflrmkswrydwdkdwdyrwskmrlfqizjezd",
                "uvebspqckawkhbrtlqwblfwzfptanhiglaabjea",
                True,
            ),
            ("pvhmupgqeltozftlmfjjde", "yjgpzbezspnnpszebzmhvp", True),
            ("abcxyz", "qqqcba", True),
            ("cbaqqq", "zyxabc", True),
            ("abaaaa", "zzzzzz", True),
            ("abcdef", "abcdef", False),
            ("aaaa", "bbbb", True),
            ("babbab", "abbbba", True),
            ("bbbaaaa", "bababaa", False),
            ("bbaa", "aaab", True),
            ("abaabaab", "bbaabbab", False),
            ("ab", "ab", False),
            ("bbaab", "bbbba", True),
        ],
    )
    def test_check_palindrome_formation(self, a: str, b: str, expected: bool):
        result = run_check_palindrome_formation(Solution, a, b)
        assert_check_palindrome_formation(result, expected)

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            pytest.param("a" * 100000, "b" * 100000, True, id="all-a-all-b"),
            pytest.param("ab" * 50000, "cd" * 50000, False, id="no-match"),
            pytest.param(
                "a" * 50000 + "c" * 50000, "d" * 50000 + "a" * 50000, True, id="cross-middle"
            ),
            pytest.param(
                "a" * 49999 + "bc" + "d" * 49999,
                "e" * 50000 + "f" + "a" * 49999,
                False,
                id="middle-mismatch",
            ),
        ],
    )
    def test_check_palindrome_formation_near_limits(self, a: str, b: str, expected: bool):
        result = run_check_palindrome_formation(Solution, a, b)
        assert_check_palindrome_formation(result, expected)
