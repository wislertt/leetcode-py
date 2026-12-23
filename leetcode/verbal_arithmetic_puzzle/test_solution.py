import pytest

from leetcode_py import logged_test

from .helpers import assert_is_solvable, run_is_solvable
from .solution import Solution


class TestVerbalArithmeticPuzzle:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "words, result, expected",
        [
            (["SEND", "MORE"], "MONEY", True),
            (["SIX", "SEVEN", "SEVEN"], "TWENTY", True),
            (["LEET", "CODE"], "POINT", False),
            (["A", "B"], "C", True),
            (["A", "A"], "A", True),
            (["A", "B"], "A", True),
            (["AB", "B"], "A", False),
            (["AA", "BB"], "CC", True),
            (["A", "A"], "BC", True),
            (["ABC", "A"], "AB", False),
            (["TWO", "TWO"], "FOUR", True),
            (["THIS", "IS", "TOO"], "FUNNY", True),
            (["GREEN", "BLUE"], "BLACK", True),
            (["AB", "CD"], "EFGH", False),
            (["ABCDE", "FGHIJ"], "ABCDE", False),
            (["AAAAAAA", "AAAAAAA", "AAAAAAA", "AAAAAAA", "AAAAAAA"], "BBBBBBB", True),
            (["ABABABA", "BABABAB", "ABABABA", "BABABAB", "ABABABA"], "CDCDCDC", True),
            (["CBB", "DA"], "BED", True),
            (["EC", "D", "AEB"], "BEB", True),
            (["EAB", "DAE", "E"], "EDB", False),
            (["D", "EBC"], "EBD", True),
        ],
    )
    def test_is_solvable(self, words: list[str], result: str, expected: bool):
        result_value = run_is_solvable(Solution, words, result)
        assert_is_solvable(result_value, expected)
