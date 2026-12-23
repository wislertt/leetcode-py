import pytest

from leetcode_py import logged_test

from .helpers import assert_group_strings, run_group_strings
from .solution import Solution


class TestGroupsOfStrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "words, expected",
        [
            (["a", "b", "ab", "cde"], [2, 3]),
            (["a", "ab", "abc"], [1, 3]),
            (["a"], [1, 1]),
            (["abcdefghijklmnopqrstuvwxyz"], [1, 1]),
            (["ab", "ba", "ab"], [1, 3]),
            (["ab", "cd"], [2, 1]),
            (["abc", "abd"], [1, 2]),
            (["a", "abc"], [2, 1]),
            (["ab", "bc", "cd", "de"], [1, 4]),
            (["abc", "def", "ab", "de", "xyz"], [3, 2]),
            (["web", "a", "te", "hsx", "v", "k", "a", "roh"], [5, 4]),
            (["dfc", "e", "gd", "cb", "egac", "bdef", "fg", "cb"], [6, 2]),
            (["gah", "af", "cdaj", "achg", "g", "e", "af", "hdei", "b", "h"], [5, 4]),
            (
                ["efd", "dag", "bdeh", "cag", "e", "gef", "bfeg", "ca", "fc", "hda", "fdbg", "h"],
                [4, 5],
            ),
        ],
    )
    def test_group_strings(self, words: list[str], expected: list[int]):
        result = run_group_strings(Solution, words)
        assert_group_strings(result, expected)

    @pytest.mark.parametrize(
        "words, expected",
        [
            (["a"] * 20000, [1, 20000]),
            (["abc", "def"] * 10000, [2, 10000]),
            (list("abcdefghijklmnopqrstuvwxyz") * 769, [1, 19994]),
        ],
    )
    def test_group_strings_near_limits(self, words: list[str], expected: list[int]):
        result = run_group_strings(Solution, words)
        assert_group_strings(result, expected)
