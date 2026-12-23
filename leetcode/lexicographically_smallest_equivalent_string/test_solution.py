import pytest

from leetcode_py import logged_test

from .helpers import assert_smallest_equivalent_string, run_smallest_equivalent_string
from .solution import Solution


class TestLexicographicallySmallestEquivalentString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s1, s2, base_str, expected",
        [
            ("parker", "morris", "parser", "makkek"),
            ("hello", "world", "hold", "hdld"),
            ("leetcode", "programs", "sourcecode", "aauaaaaada"),
            ("abc", "cde", "eed", "aab"),
            ("a", "a", "a", "a"),
            ("a", "a", "z", "z"),
            ("z", "a", "z", "a"),
            ("a", "z", "zzz", "aaa"),
            ("abc", "abc", "cba", "cba"),
            ("aaaa", "bbbb", "abab", "aaaa"),
            ("zyx", "yxw", "wxyz", "wwww"),
            ("bdac", "acbd", "abcd", "aacc"),
            (
                "abcdefghijklmnopqrstuvwxy",
                "bcdefghijklmnopqrstuvwxyz",
                "zyxwvutsrqponmlkjihgfedcba",
                "aaaaaaaaaaaaaaaaaaaaaaaaaa",
            ),
            (
                "zyxwvutsrqponmlkjihgfedcb",
                "yxwvutsrqponmlkjihgfedcba",
                "abcdefghijklmnopqrstuvwxyz",
                "aaaaaaaaaaaaaaaaaaaaaaaaaa",
            ),
            (
                "abcdefghijklm",
                "zyxwvutsrqpon",
                "abcdefghijklmnopqrstuvwxyz",
                "abcdefghijklmmlkjihgfedcba",
            ),
            ("ech", "cad", "bchdehcd", "baddadad"),
            ("hkabh", "fagll", "hjaflikgkl", "bjabbiaaab"),
            ("epwoqepu", "yccpxzof", "ncmsjqobucqkowz", "ncmsjqcbfcqkcce"),
            ("ktupvzkhzqwn", "ziiamcofvkps", "dbiofksxwgayglduxumz", "dbicfcnxagaygldixicc"),
            (
                "omhvqlrdcpiuows",
                "tdtryutanokldbp",
                "xyoepephpfhbhmvcwploliuwvgsglr",
                "xqaeaeaaafabaaacbalalilbagagla",
            ),
            (
                "kqtnzzolwqtksqtpwpqsxsqyrtwnzvoyyvptzskuvvwopplxqnwpqxurrlkz",
                "suutklqquskvoxtnxmswzswnkpyymlpxmrolsuxxxutumpxsqylmyozxwkyw",
                "xqzmznyvswxuozxwxyxzkkkskwwvrzonymulrktutxzozwsrzmxmxxwnuwnv",
                "kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk",
            ),
        ],
    )
    def test_smallest_equivalent_string(self, s1: str, s2: str, base_str: str, expected: str):
        result = run_smallest_equivalent_string(Solution, s1, s2, base_str)
        assert_smallest_equivalent_string(result, expected)
