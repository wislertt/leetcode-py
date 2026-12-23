import pytest

from leetcode_py import logged_test

from .helpers import assert_count_vowel_strings, run_count_vowel_strings
from .solution import Solution


class TestCountSortedVowelStrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, 5),
            (2, 15),
            (33, 66045),
            (3, 35),
            (4, 70),
            (5, 126),
            (6, 210),
            (7, 330),
            (10, 1001),
            (15, 3876),
            (20, 10626),
            (25, 23751),
            (40, 135751),
            (49, 292825),
            (50, 316251),
        ],
    )
    def test_count_vowel_strings(self, n: int, expected: int):
        result = run_count_vowel_strings(Solution, n)
        assert_count_vowel_strings(result, expected)
