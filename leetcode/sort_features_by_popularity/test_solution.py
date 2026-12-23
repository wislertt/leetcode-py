import pytest

from leetcode_py import logged_test

from .helpers import assert_sort_features, run_sort_features
from .solution import Solution


class TestSortFeaturesByPopularity:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "features, responses, expected",
        [
            (
                ["cooler", "lock", "touch"],
                ["i like cooler cooler", "lock touch cool", "locker like touch"],
                ["touch", "cooler", "lock"],
            ),
            (["a", "aa", "b", "c"], ["a", "a aa", "a a a a a", "b a"], ["a", "aa", "b", "c"]),
            (["a"], ["a"], ["a"]),
            (["a"], ["b"], ["a"]),
            (["z", "y", "x"], ["q r s"], ["z", "y", "x"]),
            (["z", "y", "x"], ["x", "x y", "x y z"], ["x", "y", "z"]),
            (["a", "b", "c"], ["a b c", "c b a"], ["a", "b", "c"]),
            (["cat", "dog"], ["dog dog dog", "cat", "cat"], ["cat", "dog"]),
            (["cat", "cats"], ["cats cats", "concat scatter"], ["cats", "cat"]),
            (["abcdefghij", "j"], ["j abcdefghij", "abcdefghij"], ["abcdefghij", "j"]),
            (
                ["one", "two", "three", "four"],
                ["four three", "three two", "four three one"],
                ["three", "four", "one", "two"],
            ),
            (["m", "n", "o", "p"], ["p", "p o", "p o n", "p o n m", "m"], ["p", "o", "m", "n"]),
            (["b", "a"], ["a b", "b a"], ["b", "a"]),
            (["x", "y"], ["y y y y", "x", "x"], ["x", "y"]),
        ],
    )
    def test_sort_features(self, features: list[str], responses: list[str], expected: list[str]):
        result = run_sort_features(Solution, features, responses)
        assert_sort_features(result, expected)

    @pytest.mark.parametrize(
        "features, responses, expected",
        [
            (
                [
                    a + b + c + d
                    for a in "abcdefghij"
                    for b in "abcdefghij"
                    for c in "abcdefghij"
                    for d in "abcdefghij"
                ],
                ["jjjj"] * 100,
                [
                    "jjjj",
                    *[
                        a + b + c + d
                        for a in "abcdefghij"
                        for b in "abcdefghij"
                        for c in "abcdefghij"
                        for d in "abcdefghij"
                    ][:-1],
                ],
            ),
            (
                [
                    a + b + c + d
                    for a in "abcdefghij"
                    for b in "abcdefghij"
                    for c in "abcdefghij"
                    for d in "abcdefghij"
                ],
                [" ".join(["aaab"] * 200)] * 100,
                [
                    "aaab",
                    "aaaa",
                    *[
                        a + b + c + d
                        for a in "abcdefghij"
                        for b in "abcdefghij"
                        for c in "abcdefghij"
                        for d in "abcdefghij"
                    ][2:],
                ],
            ),
        ],
    )
    def test_sort_features_near_limits(
        self, features: list[str], responses: list[str], expected: list[str]
    ):
        result = run_sort_features(Solution, features, responses)
        assert_sort_features(result, expected)
