import pytest

from leetcode_py import logged_test

from .helpers import assert_min_steps, run_min_steps
from .solution import Solution


class TestMinimumNumberOfStepsToMakeTwoStringsAnagram:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, t, expected",
        [
            ("bab", "aba", 1),
            ("leetcode", "practice", 5),
            ("anagram", "mangaar", 0),
            ("a", "a", 0),
            ("a", "b", 1),
            ("ab", "ba", 0),
            ("aaaa", "bbbb", 4),
            ("aabb", "abbb", 1),
            ("abc", "def", 3),
            ("aaab", "abbb", 2),
            ("abcdefg", "gfedcba", 0),
            ("xxyyzz", "xyzzzz", 2),
            ("friend", "family", 4),
            ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcbb", 1),
        ],
    )
    def test_min_steps(self, s: str, t: str, expected: int):
        result = run_min_steps(Solution, s, t)
        assert_min_steps(result, expected)

    @pytest.mark.parametrize(
        "s, t, expected",
        [
            pytest.param("a" * 50000, "b" * 50000, 50000, id="all-different"),
            pytest.param("z" * 50000, "z" * 50000, 0, id="all-same"),
            pytest.param("ab" * 25000, "ba" * 25000, 0, id="permutation"),
            pytest.param("a" * 25000 + "b" * 25000, "a" * 50000, 25000, id="half"),
        ],
    )
    def test_min_steps_near_limits(self, s: str, t: str, expected: int):
        result = run_min_steps(Solution, s, t)
        assert_min_steps(result, expected)
