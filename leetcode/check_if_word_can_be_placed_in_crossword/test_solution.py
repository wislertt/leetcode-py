import pytest

from leetcode_py import logged_test

from .helpers import assert_place_word_in_crossword, run_place_word_in_crossword
from .solution import Solution


class TestCheckIfWordCanBePlacedInCrossword:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "board, word, expected",
        [
            ([["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], "abc", True),
            ([[" ", "#", "a"], [" ", "#", "c"], [" ", "#", "a"]], "ac", False),
            ([["#", " ", "#"], [" ", " ", "#"], ["#", " ", "c"]], "ca", True),
            ([[" "]], "a", True),
            ([["#"]], "a", False),
            ([["a"]], "a", True),
            ([["b"]], "a", False),
            ([[" ", " ", " "]], "ab", False),
            ([[" ", " ", "#", " "]], "ab", True),
            ([["c", " ", "a"]], "abc", True),
            ([["a", " ", "c"]], "abd", False),
            ([[" "], [" "], ["#"], ["z"]], "zz", True),
            ([["a"], [" "], ["#"]], "ba", True),
            ([["#", " ", " ", " ", "#"]], "aaa", True),
            ([["#", " ", " ", " ", "#"]], "aa", False),
            ([["x", "a"], ["b", "y"]], "xy", False),
            ([["x", "#"], [" ", "y"]], "xz", True),
            ([[" ", "a"], ["b", "#"], [" ", "a"], ["b", "b"]], "aa", True),
            ([["a", "b"], [" ", "a"]], "a", False),
            ([[" ", " "], ["a", "b"], ["b", "#"], ["b", " "]], "bbbb", False),
            ([["a", " ", " ", "#"], ["#", "b", "a", "#"]], "aba", True),
            ([[" ", "b"], ["b", " "]], "b", False),
            ([[" ", " "], ["#", "a"]], "ab", True),
        ],
    )
    def test_place_word_in_crossword(self, board: list[list[str]], word: str, expected: bool):
        result = run_place_word_in_crossword(Solution, board, word)
        assert_place_word_in_crossword(result, expected)

    @pytest.mark.parametrize(
        "board, word, expected",
        [
            pytest.param([[" "] * 200000], "a" * 200000, True, id="one-long-row"),
            pytest.param(
                [[" "] for _ in range(200000)], "a" * 199999, False, id="one-long-column-short-word"
            ),
            pytest.param([[" "] * 500 for _ in range(400)], "a" * 500, True, id="wide-open-grid"),
            pytest.param([["#", " "] * 250 for _ in range(400)], "ab", False, id="striped-grid"),
        ],
    )
    def test_place_word_in_crossword_near_limits(
        self, board: list[list[str]], word: str, expected: bool
    ):
        result = run_place_word_in_crossword(Solution, board, word)
        assert_place_word_in_crossword(result, expected)
