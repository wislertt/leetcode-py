import pytest

from leetcode_py import logged_test

from .helpers import assert_count_quadruples, run_count_quadruples
from .solution import Solution


class TestCountPairsOfEqualSubstringsWithMinimumDifference:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "first_string, second_string, expected",
        [
            ("abcd", "bccda", 1),
            ("ab", "cd", 0),
            ("a", "a", 1),
            ("a", "b", 0),
            ("abc", "abc", 3),
            ("abc", "cba", 1),
            ("cba", "abc", 1),
            ("aaaa", "aaaa", 1),
            ("zzzab", "ba", 1),
            ("abab", "baba", 1),
            ("abcdefghijklmnopqrstuvwxyz", "abcdefghijklmnopqrstuvwxyz", 26),
            ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba", 1),
            ("leetcode", "practice", 1),
            ("xyz", "aaaxbbbyccz", 1),
            ("cade", "fccafddbcb", 1),
            ("ffbdcacabe", "afac", 1),
            ("fefcafeabfba", "dfcaebce", 1),
            ("aabdeb", "aafdc", 1),
            ("bdbbdd", "ffbbfceebeca", 1),
            ("addaeafcab", "efdd", 1),
        ],
    )
    def test_count_quadruples(self, first_string: str, second_string: str, expected: int):
        result = run_count_quadruples(Solution, first_string, second_string)
        assert_count_quadruples(result, expected)

    @pytest.mark.parametrize(
        "first_string, second_string, expected",
        [
            pytest.param("a" * 200000, "a" * 200000, 1, id="all-a"),
            pytest.param("a" * 200000, "b" * 200000, 0, id="disjoint"),
            pytest.param(
                "abcdefghijklmnopqrstuvwxyz" * 7692,
                "abcdefghijklmnopqrstuvwxyz",
                26,
                id="alphabet-ties",
            ),
            pytest.param("b" * 199999 + "a", "a" + "c" * 199999, 1, id="match-at-far-ends"),
            pytest.param("a" + "b" * 199999, "b" * 199999 + "a", 1, id="best-pair"),
        ],
    )
    def test_count_quadruples_near_limits(
        self, first_string: str, second_string: str, expected: int
    ):
        result = run_count_quadruples(Solution, first_string, second_string)
        assert_count_quadruples(result, expected)
