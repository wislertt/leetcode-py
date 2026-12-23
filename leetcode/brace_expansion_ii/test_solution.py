import pytest

from leetcode_py import logged_test

from .helpers import assert_brace_expansion_ii, run_brace_expansion_ii
from .solution import Solution


class TestBraceExpansionII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "expression, expected",
        [
            ("{a,b}{c,{d,e}}", ["ac", "ad", "ae", "bc", "bd", "be"]),
            ("{{a,z},a{b,c},{ab,z}}", ["a", "ab", "ac", "z"]),
            ("a", ["a"]),
            ("w", ["w"]),
            ("{a,b,c}", ["a", "b", "c"]),
            ("{{a,b},{b,c}}", ["a", "b", "c"]),
            ("{a,b}{c,d}", ["ac", "ad", "bc", "bd"]),
            (
                "a{b,c}{d,e}f{g,h}",
                ["abdfg", "abdfh", "abefg", "abefh", "acdfg", "acdfh", "acefg", "acefh"],
            ),
            ("leetcode", ["leetcode"]),
            (
                "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefgh",
                ["abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefgh"],
            ),
            ("{z,y,x,b,a}", ["a", "b", "x", "y", "z"]),
            ("{a,a}", ["a"]),
            ("{a,a}{a,a}{a,a}{a,a}{a,a}{a,a}{a,a}{a,a}{a,a}{a,a}{a,a}{a,a}", ["aaaaaaaaaaaa"]),
            ("{a,aa}{a,aa}{a,aa}", ["aaa", "aaaa", "aaaaa", "aaaaaa"]),
            ("{{{{{a,b},c},d},e},f}", ["a", "b", "c", "d", "e", "f"]),
            ("x{a,b}y", ["xay", "xby"]),
            ("{ab,a}{c,bc}", ["abbc", "abc", "ac"]),
            ("{a,b{c,d{e,f{g,h}}}}", ["a", "bc", "bde", "bdfg", "bdfh"]),
            ("{{a,b}{c,d},{a,b}c,e}", ["ac", "ad", "bc", "bd", "e"]),
            (
                "{a{x,y},b}{c,{d,e}z}",
                ["axc", "axdz", "axez", "ayc", "aydz", "ayez", "bc", "bdz", "bez"],
            ),
            (
                "{{b{acc,baa},{a,a,cca},{b,cc,bbc}c}b,a}",
                ["a", "ab", "baccb", "bbaab", "bbccb", "bcb", "ccab", "cccb"],
            ),
            (
                "cc{{{ba,cba,bc},{a,ab,bac}}a,baa,b}",
                ["ccaa", "ccaba", "ccb", "ccbaa", "ccbaca", "ccbca", "cccbaa"],
            ),
            ("{a,{a,aba,b{bbc,c}},b}a", ["aa", "abaa", "ba", "bbbca", "bca"]),
            ("b{bc,{{bb,bc},{aab,ac}}}", ["baab", "bac", "bbb", "bbc"]),
            (
                "{{ba{c,cb,aaa},{ac,bcc,a},c}c,cb}a",
                ["aca", "acca", "baaaaca", "bacbca", "bacca", "bccca", "cba", "cca"],
            ),
        ],
    )
    def test_brace_expansion_ii(self, expression: str, expected: list[str]):
        result = run_brace_expansion_ii(Solution, expression)
        assert_brace_expansion_ii(result, expected)
