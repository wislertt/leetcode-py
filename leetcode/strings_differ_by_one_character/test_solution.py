import pytest

from leetcode_py import logged_test

from .helpers import assert_differ_by_one, run_differ_by_one
from .solution import Solution


class TestStringsDifferByOneCharacter:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "dict, expected",
        [
            (["abcd", "acbd", "aacd"], True),
            (["ab", "cd", "yz"], False),
            (["abcd", "cccc", "abyd", "abab"], True),
            (["a"], False),
            (["a", "b"], True),
            (["abc"], False),
            (["ab", "ba"], False),
            (["abc", "abd"], True),
            (["abc", "xbc"], True),
            (["abc", "axc"], True),
            (["abc", "bca", "cab"], False),
            (["aaaa", "aabb", "bbaa", "bbbb"], False),
            (["abcde", "fghij", "klmno", "abcdz"], True),
            (["aab", "aba", "baa", "aaa"], True),
            (["aaa", "abb", "bab", "bba"], False),
            (["zzzz", "yyzz", "zzyy", "yyyy", "zyyy"], True),
            (["aabc", "acaa", "baac", "bbba"], False),
            (["abca", "acac", "baba", "caab", "ccca"], False),
            (["abbca", "acbcc", "accab", "cbccc", "ccaab"], False),
            (
                ["aabccc", "babaca", "babcbc", "bbaaaa", "bbaaab", "bbacac", "bbbabb", "cababa"],
                True,
            ),
        ],
    )
    def test_differ_by_one(self, dict: list[str], expected: bool):
        result = run_differ_by_one(Solution, dict)
        assert_differ_by_one(result, expected)

    @pytest.mark.parametrize(
        "dict, expected",
        [
            pytest.param(["a" * 50000, "a" * 49999 + "b"], True, id="long-pair-last"),
            pytest.param(["a" * 50000, "b" + "a" * 49999], True, id="long-pair-first"),
            pytest.param(["a" * 50000, "a" * 49998 + "bb"], False, id="long-pair-two"),
            pytest.param(
                ["".join(chr(97 + i // 10**k % 10) * 2 for k in range(4)) for i in range(10000)],
                False,
                id="many-words-none",
            ),
            pytest.param(
                ["".join(chr(97 + i // 10**k % 10) * 2 for k in range(4)) for i in range(10000)]
                + ["jjjjjjjz"],
                True,
                id="many-words-last",
            ),
        ],
    )
    def test_differ_by_one_near_limits(self, dict: list[str], expected: bool):
        result = run_differ_by_one(Solution, dict)
        assert_differ_by_one(result, expected)
