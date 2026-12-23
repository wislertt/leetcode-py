import pytest

from leetcode_py import logged_test

from .helpers import assert_min_steps, run_min_steps
from .solution import Solution


class TestMinimumNumberOfStepsToMakeTwoStringsAnagramII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, t, expected",
        [
            ("leetcode", "coats", 7),
            ("night", "thing", 0),
            ("a", "a", 0),
            ("a", "b", 2),
            ("a", "aaaa", 3),
            ("aaaa", "a", 3),
            ("abc", "def", 6),
            ("aab", "abb", 2),
            ("aabbcc", "abcabc", 0),
            ("abcdefg", "abc", 4),
            ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba", 0),
            ("abcdefghijklmnopqrstuvwxyz", "z", 25),
            ("addbddbc", "edaedeaccec", 11),
            ("aeadeaebdedcced", "ecaabdcaddeaaeeaea", 5),
            ("eecdaebaebcceccbeeaeabbaebcbad", "bbeedcdcdbecdacdcdaadccbaacccecdc", 21),
        ],
    )
    def test_min_steps(self, s: str, t: str, expected: int):
        result = run_min_steps(Solution, s, t)
        assert_min_steps(result, expected)

    @pytest.mark.parametrize(
        "s, t, expected",
        [
            pytest.param("a" * 200000, "a" * 200000, 0, id="all-same"),
            pytest.param("a" * 200000, "b" * 200000, 400000, id="disjoint"),
            pytest.param("a" * 200000, "a" * 1, 199999, id="long-vs-one"),
            pytest.param(
                "abcdefghijklmnopqrstuvwxyz" * 7692,
                "zyxwvutsrqponmlkjihgfedcba" * 7692,
                0,
                id="reversed-alphabet",
            ),
        ],
    )
    def test_min_steps_near_limits(self, s: str, t: str, expected: int):
        result = run_min_steps(Solution, s, t)
        assert_min_steps(result, expected)
