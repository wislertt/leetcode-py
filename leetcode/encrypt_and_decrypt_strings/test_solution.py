from typing import Any

import pytest

from leetcode_py import logged_test

from .helpers import assert_encrypter, run_encrypter
from .solution import Encrypter


class TestEncryptAndDecryptStrings:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["Encrypter", "encrypt", "decrypt"],
                [
                    [
                        ["a", "b", "c", "d"],
                        ["ei", "zf", "ei", "am"],
                        ["abcd", "acbd", "adbc", "badc", "dacb", "cadb", "cbda", "abad"],
                    ],
                    ["abcd"],
                    ["eizfeiam"],
                ],
                [None, "eizfeiam", 2],
            ),
            (
                ["Encrypter", "encrypt", "decrypt", "decrypt"],
                [[["a"], ["zz"], ["a"]], ["a"], ["zz"], ["aa"]],
                [None, "zz", 1, 0],
            ),
            (
                ["Encrypter", "encrypt", "decrypt", "decrypt", "decrypt"],
                [[["a"], ["ab"], ["a", "aa", "aaa"]], ["aaa"], ["ab"], ["abab"], ["ababababab"]],
                [None, "ababab", 1, 1, 0],
            ),
            (
                ["Encrypter", "encrypt", "decrypt", "decrypt"],
                [[["a", "b"], ["cd", "cd"], ["aa", "ab", "ba", "bb"]], ["ab"], ["cdcd"], ["cd"]],
                [None, "cdcd", 4, 0],
            ),
            (
                ["Encrypter", "decrypt", "decrypt", "decrypt", "encrypt"],
                [[["a", "b"], ["xy", "yx"], ["ab", "ba"]], ["xyyx"], ["yxxy"], ["xyxy"], ["ba"]],
                [None, 1, 1, 0, "yxxy"],
            ),
            (
                ["Encrypter", "decrypt", "decrypt", "decrypt", "encrypt"],
                [[["a", "b"], ["aa", "bb"], ["az", "ab", "z"]], ["aabb"], ["aaaa"], ["bb"], ["ba"]],
                [None, 1, 0, 0, "bbaa"],
            ),
            (
                ["Encrypter", "decrypt", "decrypt", "decrypt"],
                [
                    [["a", "b", "c"], ["ab", "ba", "aa"], ["abc", "cab"]],
                    ["abbaaa"],
                    ["baab"],
                    ["aaabba"],
                ],
                [None, 1, 0, 1],
            ),
            (
                ["Encrypter", "encrypt", "encrypt", "decrypt"],
                [
                    [["x", "y", "z"], ["qq", "rr", "ss"], ["xyz", "zyx", "xxx"]],
                    ["zzz"],
                    ["xyz"],
                    ["ssrrqq"],
                ],
                [None, "ssssss", "qqrrss", 1],
            ),
            (
                ["Encrypter", "decrypt", "decrypt", "decrypt", "decrypt", "decrypt"],
                [
                    [
                        ["a", "b", "c", "d"],
                        ["ab", "ab", "ab", "ba"],
                        ["b", "dca", "ad", "d", "cc", "a", "bc"],
                    ],
                    ["ab"],
                    ["ab"],
                    ["abab"],
                    ["abab"],
                    ["abba"],
                ],
                [None, 2, 2, 2, 2, 1],
            ),
            (
                ["Encrypter", "decrypt", "decrypt", "decrypt", "encrypt", "decrypt", "decrypt"],
                [
                    [["a", "b"], ["aa", "ab"], ["b", "bb", "ab", "a", "bba", "bbb", "ba"]],
                    ["aaabaa"],
                    ["aa"],
                    ["aaabab"],
                    ["ab"],
                    ["abaaaa"],
                    ["aaab"],
                ],
                [None, 0, 1, 0, "aaab", 0, 1],
            ),
            (
                ["Encrypter", "encrypt", "encrypt", "decrypt"],
                [
                    [
                        ["a", "b", "c"],
                        ["ba", "ba", "ba"],
                        ["a", "bb", "b", "ba", "acb", "c", "cab"],
                    ],
                    ["baa"],
                    ["bc"],
                    ["bababa"],
                ],
                [None, "bababa", "baba", 2],
            ),
            (
                ["Encrypter", "decrypt", "decrypt", "encrypt", "decrypt"],
                [
                    [
                        ["a", "b", "c", "d"],
                        ["ba", "ab", "ab", "ba"],
                        ["ba", "c", "b", "acc", "d", "db", "dca"],
                    ],
                    ["ab"],
                    ["ba"],
                    ["d"],
                    ["babaab"],
                ],
                [None, 2, 1, "ba", 0],
            ),
        ],
    )
    def test_encrypter(
        self, operations: list[str], inputs: list[list[Any]], expected: list[str | int | None]
    ):
        result, _ = run_encrypter(Encrypter, operations, inputs)
        assert_encrypter(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["Encrypter", "decrypt", "decrypt"],
                [
                    [
                        [*"abcdefghijklmnopqrstuvwxyz"],
                        ["aa"] * 26,
                        [chr(97 + i // 26) + chr(97 + i % 26) + "a" * 98 for i in range(100)],
                    ],
                    ["a" * 200],
                    ["b" * 200],
                ],
                [None, 100, 0],
            ),
            (
                ["Encrypter", *["encrypt"] * 100, *["decrypt"] * 100],
                [
                    [
                        [*"abcdefghijklmnopqrstuvwxyz"],
                        [c + c for c in "abcdefghijklmnopqrstuvwxyz"],
                        ["z" * 100, "a" * 100],
                    ],
                    *[["z" * 2000]] * 100,
                    *[["z" * 200]] * 100,
                ],
                [None, *["z" * 4000] * 100, *[1] * 100],
            ),
        ],
    )
    def test_encrypter_near_limits(
        self, operations: list[str], inputs: list[list[Any]], expected: list[str | int | None]
    ):
        result, _ = run_encrypter(Encrypter, operations, inputs)
        assert_encrypter(result, expected)
