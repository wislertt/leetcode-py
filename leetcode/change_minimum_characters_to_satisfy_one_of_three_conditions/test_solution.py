import pytest

from leetcode_py import logged_test

from .helpers import assert_min_characters, run_min_characters
from .solution import Solution


class TestChangeMinimumCharactersToSatisfyOneOfThreeConditions:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "a, b, expected",
        [
            ("aba", "caa", 2),
            ("dabadd", "cda", 3),
            ("a", "a", 0),
            ("a", "b", 0),
            ("z", "a", 0),
            ("z", "z", 0),
            ("a", "zzzz", 0),
            ("abc", "abc", 3),
            ("aaaa", "aaaa", 0),
            ("azazaz", "zaza", 5),
            ("abcdef", "uvwxyz", 0),
            ("aaaaabz", "bbbbbba", 3),
            ("cbabbb", "ccbc", 2),
            ("egdaegcf", "hbhhgea", 4),
            ("gesxtdp", "cocwocop", 5),
        ],
    )
    def test_min_characters(self, a: str, b: str, expected: int):
        result = run_min_characters(Solution, a, b)
        assert_min_characters(result, expected)

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            pytest.param("a" * 100000, "z" * 100000, 0, id="all-a-all-z"),
            pytest.param("z" * 100000, "z" * 100000, 0, id="all-z"),
            pytest.param("ab" * 50000, "ab" * 50000, 100000, id="alternating"),
            pytest.param(
                "abcdefghijklmnopqrstuvwxyz" * 3846,
                "abcdefghijklmnopqrstuvwxyz" * 3846,
                99996,
                id="all-letters",
            ),
        ],
    )
    def test_min_characters_near_limits(self, a: str, b: str, expected: int):
        result = run_min_characters(Solution, a, b)
        assert_min_characters(result, expected)
