import pytest

from leetcode_py import logged_test

from .helpers import assert_can_convert, run_can_convert
from .solution import Solution


class TestStringTransformsIntoAnotherString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "str1, str2, expected",
        [
            ("aabcc", "ccdee", True),
            ("leetcode", "codeleet", False),
            ("a", "a", True),
            ("a", "b", True),
            ("aa", "ab", False),
            ("ab", "aa", True),
            ("ab", "ba", True),
            ("abc", "bca", True),
            ("abcabc", "bcabca", True),
            ("abcabc", "bcabcd", False),
            ("aabbcc", "zzzzzz", True),
            ("zzzzzz", "aabbcc", False),
            ("abcdefghijklmnopqrstuvwxyz", "abcdefghijklmnopqrstuvwxyz", True),
            ("abcdefghijklmnopqrstuvwxyz", "bcdefghijklmnopqrstuvwxyza", False),
            ("abcdefghijklmnopqrstuvwxyz", "bacdefghijklmnopqrstuvwxyz", False),
            ("abcdefghijklmnopqrstuvwxyz", "bcdefghijklmnopqrstuvwxyzz", True),
            ("abcdefghijklmnopqrstuvwxyz", "bacdefghijklmnopqrstuvwxyc", True),
            ("abcdefghijklmnopqrstuvwxy", "bcdefghijklmnopqrstuvwxya", True),
            ("abcdefghijklmnopqrstuvwxyza", "bcdefghijklmnopqrstuvwxyzac", False),
            (
                "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz",
                "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz",
                True,
            ),
            ("aefffebdeeacbfbbcefffeebdbbbdd", "advvvdlqddanlvllndvvvddlqlllqq", True),
            ("fdacfbaaccecbdfccfecdbbebbbeca", "fpjofmjjoowompfoofwopmmwmmmwoj", True),
            ("bcedddeeabdcbdcbfaeffbfedddcea", "fyhmmmhhwfmyfmyfuwhuufuhmmmyhw", True),
            ("aebddbcceeeecaebcddafdcaadccca", "qsttttuussssuqstuttqotuqqtuuuq", True),
            ("aebddbcceeeecaebcddafdcaadccca", "qsttttuussssuqstuttqotuqqtuuua", False),
        ],
    )
    def test_can_convert(self, str1: str, str2: str, expected: bool):
        result = run_can_convert(Solution, str1, str2)
        assert_can_convert(result, expected)
