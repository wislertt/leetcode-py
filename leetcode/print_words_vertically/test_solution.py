import pytest

from leetcode_py import logged_test

from .helpers import assert_print_vertically, run_print_vertically
from .solution import Solution


class TestPrintWordsVertically:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("HOW ARE YOU", ["HAY", "ORO", "WEU"]),
            ("TO BE OR NOT TO BE", ["TBONTB", "OEROOE", "   T"]),
            ("CONTEST IS COMING", ["CIC", "OSO", "N M", "T I", "E N", "S G", "T"]),
            ("A", ["A"]),
            ("HELLO", ["H", "E", "L", "L", "O"]),
            ("A B C", ["ABC"]),
            ("AB CD EF", ["ACE", "BDF"]),
            ("ABC AB A", ["AAA", "BB", "C"]),
            ("A AB ABC", ["AAA", " BB", "  C"]),
            ("LONG A A LONG", ["LAAL", "O  O", "N  N", "G  G"]),
            ("A LONGEST A", ["ALA", " O", " N", " G", " E", " S", " T"]),
            ("SAME SAME SAME", ["SSS", "AAA", "MMM", "EEE"]),
            ("I AM HERE", ["IAH", " ME", "  R", "  E"]),
            (
                "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG",
                ["TQBFJOTLD", "HUROUVHAO", "EIOXMEEZG", " CW PR Y", " KN S"],
            ),
        ],
    )
    def test_print_vertically(self, s: str, expected: list[str]):
        result = run_print_vertically(Solution, s)
        assert_print_vertically(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            ("A" * 200, ["A"] * 200),
            (" ".join(["Z"] * 100), ["Z" * 100]),
            (" ".join(["A"] * 50 + ["B" * 100]), ["A" * 50 + "B"] + [" " * 50 + "B"] * 99),
        ],
    )
    def test_print_vertically_near_limits(self, s: str, expected: list[str]):
        result = run_print_vertically(Solution, s)
        assert_print_vertically(result, expected)
