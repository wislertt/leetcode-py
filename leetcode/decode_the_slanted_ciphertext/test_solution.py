import pytest

from leetcode_py import logged_test

from .helpers import assert_decode_ciphertext, run_decode_ciphertext
from .solution import Solution


class TestDecodeTheSlantedCiphertext:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "encoded_text, rows, expected",
        [
            ("ch   ie   pr", 3, "cipher"),
            ("iveo    eed   l te   olc", 4, "i love leetcode"),
            ("coding", 1, "coding"),
            ("", 1, ""),
            ("", 5, ""),
            ("a", 1, "a"),
            ("a ", 2, "a"),
            ("a  b", 2, "ab"),
            ("ac b", 2, "abc"),
            ("adg   beh   cfi", 3, "abcdefghi"),
            ("   a", 2, " a"),
            ("     c  b", 3, "  b c"),
            ("a      cd   b       ", 4, "a b  c   d"),
            ("zzz    zzz    zz     zz     zz", 5, "zzzzzzzzzzzz"),
            (
                (
                    "a     b     c     d     e                                             "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                                                                      "
                    "                              "
                ),
                1000,
                "abcde",
            ),
            ("hlowrd el ol", 2, "hello world"),
            ("deaa    dbaab   edeeb", 3, "ddeebdaaeaae bb"),
            ("cddcadaa  ebecc bc", 2, "cedbdeccacd abac"),
            ("dec     c d      e      ebc     cbe", 5, "dc ece ebbcd ce"),
            ("dc   ab   db   a", 4, "dadacbb"),
            ("ca     e    b            ", 5, "c b  ae"),
        ],
    )
    def test_decode_ciphertext(self, encoded_text: str, rows: int, expected: str):
        result = run_decode_ciphertext(Solution, encoded_text, rows)
        assert_decode_ciphertext(result, expected)

    @pytest.mark.parametrize(
        "encoded_text, rows, expected",
        [
            pytest.param("a" * 1000000, 1, "a" * 1000000, id="one-row"),
            pytest.param("b" * 499999 + "  " + "b" * 499999, 2, "b" * 999998, id="two-rows"),
            pytest.param(
                "".join(" " * i + "b" + " " * (999 - i) for i in range(1000)),
                1000,
                "b" * 1000,
                id="max-rows",
            ),
            pytest.param(" " * 999999 + "c", 1, " " * 999999 + "c", id="leading-spaces"),
        ],
    )
    def test_decode_ciphertext_near_limits(self, encoded_text: str, rows: int, expected: str):
        result = run_decode_ciphertext(Solution, encoded_text, rows)
        assert_decode_ciphertext(result, expected)
