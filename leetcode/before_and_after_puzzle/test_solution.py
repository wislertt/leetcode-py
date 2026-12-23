import pytest

from leetcode_py import logged_test

from .helpers import assert_before_and_after_puzzles, run_before_and_after_puzzles
from .solution import Solution


class TestBeforeAndAfterPuzzle:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "phrases, expected",
        [
            (["writing code", "code rocks"], ["writing code rocks"]),
            (
                [
                    "mission statement",
                    "a quick bite to eat",
                    "a chip off the old block",
                    "chocolate bar",
                    "mission impossible",
                    "a man on a mission",
                    "block party",
                    "eat my words",
                    "bar of soap",
                ],
                [
                    "a chip off the old block party",
                    "a man on a mission impossible",
                    "a man on a mission statement",
                    "a quick bite to eat my words",
                    "chocolate bar of soap",
                ],
            ),
            (["a", "b", "a"], ["a"]),
            (["ab ba", "ba ab", "ab ba"], ["ab ba ab", "ba ab ba"]),
            (["a"], []),
            (["a b a"], []),
            (["a b a", "a b a"], ["a b a b a"]),
            (["a", "a", "a"], ["a"]),
            (["a", "a b", "b"], ["a b"]),
            (["cat dog", "do g", "og cat"], ["og cat dog"]),
            (["code rocks", "writing code"], ["writing code rocks"]),
            (["ab a", "a c", "a", "abc a"], ["a c", "ab a", "ab a c", "abc a", "abc a c"]),
            (["sun set", "moon rise", "star light"], []),
            (["x y", "y z", "z x"], ["x y z", "y z x", "z x y"]),
            (["a b", "b", "b c", "a b c"], ["a b", "a b c", "b c"]),
            (["a a", "a a", "a"], ["a a", "a a a"]),
            (["a ba", "b a ab", "ba a ab", "ba ab"], ["a ba a ab", "a ba ab"]),
            (["a b ba", "b", "b ba b", "b ba", "a"], ["a b ba", "b ba", "b ba b", "b ba b ba"]),
            (
                ["a a", "ba a a", "b b b", "a ab ba", "ab ab", "a a"],
                ["a a a", "a a ab ba", "a ab ba a a", "ba a a a", "ba a a ab ba"],
            ),
            (["a" * 98 + " b", "b " + "c" * 98], ["a" * 98 + " b " + "c" * 98]),
        ],
    )
    def test_before_and_after_puzzles(self, phrases: list[str], expected: list[str]):
        result = run_before_and_after_puzzles(Solution, phrases)
        assert_before_and_after_puzzles(result, expected)

    @pytest.mark.parametrize(
        "phrases, expected",
        [
            (["a" * 100] * 100, ["a" * 100]),
            (
                [a * 49 + b * 49 + " z" for a in "abcde" for b in "abcdefghij"]
                + ["z k" + a * 48 + b * 49 for a in "abcde" for b in "abcdefghij"],
                [
                    a * 49 + b * 49 + " z k" + c * 48 + d * 49
                    for a in "abcde"
                    for b in "abcdefghij"
                    for c in "abcde"
                    for d in "abcdefghij"
                ],
            ),
        ],
    )
    def test_before_and_after_puzzles_near_limits(self, phrases: list[str], expected: list[str]):
        result = run_before_and_after_puzzles(Solution, phrases)
        assert_before_and_after_puzzles(result, expected)
