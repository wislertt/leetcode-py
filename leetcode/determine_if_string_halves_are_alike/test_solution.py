import pytest

from leetcode_py import logged_test

from .helpers import assert_halves_are_alike, run_halves_are_alike
from .solution import Solution


class TestDetermineIfStringHalvesAreAlike:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("book", True),
            ("textbook", False),
            ("ab", False),
            ("bc", True),
            ("ae", True),
            ("AE", True),
            ("aA", True),
            ("xY", True),
            ("Uo", True),
            ("yw", True),
            ("aeiouAEIOU", True),
            ("aaaabbbb", False),
            ("abab", True),
            ("MerryChristmas", False),
            ("AbCdEfGh", True),
            ("bcdfaeio", False),
            ("OcobeyybxEii", True),
            ("oeObbueabIeecoZeEZOi", True),
            ("IIAcbxIbOOyxZIoybxeEbZZbEobOai", False),
        ],
    )
    def test_halves_are_alike(self, s: str, expected: bool):
        result = run_halves_are_alike(Solution, s)
        assert_halves_are_alike(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 1000, True, id="all-vowels"),
            pytest.param("b" * 1000, True, id="all-consonants"),
            pytest.param("a" * 500 + "b" * 500, False, id="vowels-first-half"),
            pytest.param("b" * 499 + "aE" + "b" * 499, True, id="one-each-side-of-middle"),
            pytest.param("a" * 500 + "E" * 499 + "z", False, id="one-short"),
        ],
    )
    def test_halves_are_alike_near_limits(self, s: str, expected: bool):
        result = run_halves_are_alike(Solution, s)
        assert_halves_are_alike(result, expected)
