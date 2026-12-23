import pytest

from leetcode_py import logged_test

from .helpers import assert_find_good_strings, run_find_good_strings
from .solution import Solution


class TestFindAllGoodStrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, s1, s2, evil, expected",
        [
            (2, "aa", "da", "b", 51),
            (8, "leetcode", "leetgoes", "leet", 0),
            (2, "gx", "gz", "x", 2),
            (1, "a", "z", "a", 25),
            (1, "a", "a", "a", 0),
            (1, "q", "q", "b", 1),
            (1, "a", "z", "ab", 26),
            (3, "aaa", "zzz", "aa", 17525),
            (3, "abc", "abc", "abc", 0),
            (4, "abab", "abzz", "aba", 650),
            (4, "aaaa", "cccc", "abab", 36558),
            (3, "aaz", "baa", "z", 601),
            (2, "cb", "zz", "z", 574),
            (4, "baca", "zaca", "a", 375000),
            (2, "zb", "zb", "z", 0),
            (2, "ca", "cb", "az", 2),
        ],
    )
    def test_find_good_strings(self, n: int, s1: str, s2: str, evil: str, expected: int):
        result = run_find_good_strings(Solution, n, s1, s2, evil)
        assert_find_good_strings(result, expected)

    @pytest.mark.parametrize(
        "n, s1, s2, evil, expected",
        [
            (500, "a" * 500, "z" * 500, "a", 169547125),
            (500, "a" * 500, "z" * 500, "a" * 50, 7679638),
            (500, "a" * 500, "z" * 500, "ab" * 25, 812008996),
            (500, "a" * 500, "a" * 500, "b", 1),
            (500, "leetcode" * 62 + "leet", "x" * 500, "leet", 619653970),
            (500, "a" * 499 + "b", "z" * 500, "a" * 49 + "b", 260830846),
        ],
    )
    def test_find_good_strings_near_limits(
        self, n: int, s1: str, s2: str, evil: str, expected: int
    ):
        result = run_find_good_strings(Solution, n, s1, s2, evil)
        assert_find_good_strings(result, expected)
