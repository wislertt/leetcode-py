import pytest

from leetcode_py import logged_test

from .helpers import assert_camel_match, run_camel_match
from .solution import Solution


class TestCamelcaseMatching:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "queries, pattern, expected",
        [
            (
                ["FooBar", "FooBarTest", "FootBall", "FrameBuffer", "ForceFeedBack"],
                "FB",
                [True, False, True, True, False],
            ),
            (
                ["FooBar", "FooBarTest", "FootBall", "FrameBuffer", "ForceFeedBack"],
                "FoBa",
                [True, False, True, False, False],
            ),
            (
                ["FooBar", "FooBarTest", "FootBall", "FrameBuffer", "ForceFeedBack"],
                "FoBaT",
                [False, True, False, False, False],
            ),
            (["a"], "a", [True]),
            (["a"], "b", [False]),
            (["A"], "a", [False]),
            (["a"], "A", [False]),
            (["abc", "ABC", "aBc"], "ac", [True, False, False]),
            (["aab", "aba", "baa"], "aa", [True, True, True]),
            (["Foo", "Foo"], "Foo", [True, True]),
            (["Fo", "F", "o"], "Foo", [False, False, False]),
            (["FooB", "BFoo", "FoBo"], "Foo", [False, False, False]),
            (["xFyBz", "FB", "BF", "FBB"], "FB", [True, True, False, False]),
            (["AAA", "AA", "AAAA"], "AAA", [True, False, False]),
            (["CamelCase", "camelCase"], "CC", [True, False]),
            (["BaBB", "BbB", "BBBb"], "BB", [False, True, False]),
            (["ABBb", "ABb", "ABB"], "AB", [False, True, False]),
            (["bbbbb", "bbbBbB", "bbbBba"], "bbb", [True, False, False]),
            (["baa", "bBaB", "baaa"], "ba", [True, False, True]),
        ],
    )
    def test_camel_match(self, queries: list[str], pattern: str, expected: list[bool]):
        result = run_camel_match(Solution, queries, pattern)
        assert_camel_match(result, expected)
