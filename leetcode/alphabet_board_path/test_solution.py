import pytest

from leetcode_py import logged_test

from .helpers import assert_alphabet_board_path, run_alphabet_board_path
from .solution import Solution


class TestAlphabetBoardPath:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "target, expected",
        [
            ("leet", "DDR!UURRR!!DDD!"),
            ("code", "RR!DDRR!UUL!R!"),
            ("a", "!"),
            ("z", "DDDDD!"),
            ("e", "RRRR!"),
            ("y", "DDDDRRRR!"),
            ("zz", "DDDDD!!"),
            ("az", "!DDDDD!"),
            ("za", "DDDDD!UUUUU!"),
            ("ze", "DDDDD!UUUUURRRR!"),
            ("ez", "RRRR!DDDDLLLLD!"),
            ("zy", "DDDDD!URRRR!"),
            ("yz", "DDDDRRRR!LLLLD!"),
            ("aaaa", "!!!!"),
            ("zebra", "DDDDD!UUUUURRRR!LLL!DDDR!UUULL!"),
            ("pizza", "DDD!UURRR!DDDLLLD!!UUUUU!"),
            ("zuzvz", "DDDDD!U!D!UR!LD!"),
            (
                "abcdefghijklmnopqrstuvwxyz",
                ("!R!R!R!R!DLLLL!R!R!R!R!DLLLL!R!R!R!R!DLLLL!R!R!R!R!DLLLL!R!R!R!R!LLLLD!"),
            ),
            (
                "zyxwvutsrqponmlkjihgfedcba",
                ("DDDDD!URRRR!L!L!L!L!URRRR!L!L!L!L!URRRR!L!L!L!L!URRRR!L!L!L!L!URRRR!L!L!L!L!"),
            ),
            ("hohdrl", "DRR!DRR!ULL!UR!DDDL!UL!"),
            ("hujcxmaaqctl", "DRR!DDDLL!UUURRRR!ULL!DDDDR!UUL!UULL!!DDDR!UUUR!DDDRR!ULLL!"),
            (
                (
                    "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
                    "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
                ),
                (
                    "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!"
                    "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!"
                ),
            ),
            (
                (
                    "ezezezezezezezezezezezezezezezezezezezezezezezezezezezezezezezezezezez"
                    "ezezezezezezezezezezezezezezez"
                ),
                (
                    "RRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDL"
                    "LLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUU"
                    "RRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDL"
                    "LLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUU"
                    "RRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDL"
                    "LLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUU"
                    "RRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDL"
                    "LLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUU"
                    "RRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDL"
                    "LLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUU"
                    "RRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDL"
                    "LLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUU"
                    "RRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDL"
                    "LLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUURRRR!DDDDLLLLD!UUUUU"
                    "RRRR!DDDDLLLLD!"
                ),
            ),
        ],
    )
    def test_alphabet_board_path(self, target: str, expected: str):
        result = run_alphabet_board_path(Solution, target)
        assert_alphabet_board_path(result, target, expected)
