import pytest

from leetcode_py import logged_test

from .helpers import assert_authentication_manager, run_authentication_manager
from .solution import AuthenticationManager


class TestDesignAuthenticationManager:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                [
                    "AuthenticationManager",
                    "renew",
                    "generate",
                    "countUnexpiredTokens",
                    "generate",
                    "renew",
                    "renew",
                    "countUnexpiredTokens",
                ],
                [[5], ["aaa", 1], ["aaa", 2], [6], ["bbb", 7], ["aaa", 8], ["bbb", 10], [15]],
                [None, None, None, 1, None, None, None, 0],
            ),
            (["AuthenticationManager", "countUnexpiredTokens"], [[1], [1]], [None, 0]),
            (
                ["AuthenticationManager", "generate", "countUnexpiredTokens"],
                [[1], ["a", 1], [2]],
                [None, None, 0],
            ),
            (
                [
                    "AuthenticationManager",
                    "generate",
                    "countUnexpiredTokens",
                    "countUnexpiredTokens",
                ],
                [[2], ["a", 1], [2], [3]],
                [None, None, 1, 0],
            ),
            (
                ["AuthenticationManager", "generate", "renew", "countUnexpiredTokens"],
                [[5], ["a", 1], ["a", 6], [7]],
                [None, None, None, 0],
            ),
            (
                [
                    "AuthenticationManager",
                    "generate",
                    "renew",
                    "countUnexpiredTokens",
                    "countUnexpiredTokens",
                ],
                [[5], ["a", 1], ["a", 5], [9], [10]],
                [None, None, None, 1, 0],
            ),
            (
                [
                    "AuthenticationManager",
                    "generate",
                    "generate",
                    "renew",
                    "countUnexpiredTokens",
                    "countUnexpiredTokens",
                ],
                [[10], ["a", 1], ["b", 2], ["a", 3], [12], [13]],
                [None, None, None, None, 1, 0],
            ),
            (
                ["AuthenticationManager", "renew", "countUnexpiredTokens"],
                [[3], ["zzzzz", 1], [2]],
                [None, None, 0],
            ),
            (
                [
                    "AuthenticationManager",
                    "generate",
                    "renew",
                    "renew",
                    "renew",
                    "countUnexpiredTokens",
                    "countUnexpiredTokens",
                ],
                [[4], ["a", 1], ["a", 4], ["a", 7], ["a", 10], [13], [14]],
                [None, None, None, None, None, 1, 0],
            ),
            (
                ["AuthenticationManager", "generate", "countUnexpiredTokens"],
                [[100000000], ["abcde", 1], [100000000]],
                [None, None, 1],
            ),
            (
                ["AuthenticationManager", "generate", "countUnexpiredTokens"],
                [[1], ["a", 99999999], [100000000]],
                [None, None, 0],
            ),
            (
                [
                    "AuthenticationManager",
                    "generate",
                    "generate",
                    "generate",
                    "countUnexpiredTokens",
                    "countUnexpiredTokens",
                    "countUnexpiredTokens",
                ],
                [[3], ["a", 1], ["b", 2], ["c", 3], [4], [5], [6]],
                [None, None, None, None, 2, 1, 0],
            ),
            (
                [
                    "AuthenticationManager",
                    "generate",
                    "generate",
                    "generate",
                    "renew",
                    "generate",
                    "generate",
                    "renew",
                    "generate",
                    "renew",
                    "generate",
                    "renew",
                    "generate",
                    "countUnexpiredTokens",
                    "generate",
                    "countUnexpiredTokens",
                ],
                [
                    [3],
                    ["ta", 2],
                    ["tb", 4],
                    ["tc", 5],
                    ["tc", 8],
                    ["td", 11],
                    ["te", 12],
                    ["td", 14],
                    ["tf", 15],
                    ["td", 17],
                    ["tg", 19],
                    ["tc", 20],
                    ["th", 22],
                    [24],
                    ["ti", 26],
                    [27],
                ],
                [
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    1,
                    None,
                    1,
                ],
            ),
            (
                [
                    "AuthenticationManager",
                    "generate",
                    "generate",
                    "generate",
                    "countUnexpiredTokens",
                    "countUnexpiredTokens",
                    "generate",
                    "generate",
                    "countUnexpiredTokens",
                    "renew",
                    "renew",
                    "generate",
                    "renew",
                    "generate",
                    "countUnexpiredTokens",
                    "countUnexpiredTokens",
                ],
                [
                    [5],
                    ["ta", 2],
                    ["tb", 3],
                    ["tc", 6],
                    [8],
                    [9],
                    ["td", 12],
                    ["te", 14],
                    [15],
                    ["tb", 17],
                    ["tb", 19],
                    ["tf", 20],
                    ["td", 21],
                    ["tg", 22],
                    [23],
                    [24],
                ],
                [None, None, None, None, 1, 1, None, None, 2, None, None, None, None, None, 2, 2],
            ),
            (
                [
                    "AuthenticationManager",
                    "generate",
                    "renew",
                    "generate",
                    "countUnexpiredTokens",
                    "generate",
                    "countUnexpiredTokens",
                    "renew",
                    "generate",
                    "renew",
                    "renew",
                    "countUnexpiredTokens",
                    "generate",
                    "renew",
                    "renew",
                    "countUnexpiredTokens",
                ],
                [
                    [5],
                    ["ta", 1],
                    ["ta", 3],
                    ["tb", 6],
                    [7],
                    ["tc", 10],
                    [13],
                    ["tb", 14],
                    ["td", 16],
                    ["ta", 19],
                    ["tc", 22],
                    [25],
                    ["te", 28],
                    ["tc", 31],
                    ["tc", 32],
                    [33],
                ],
                [
                    None,
                    None,
                    None,
                    None,
                    2,
                    None,
                    1,
                    None,
                    None,
                    None,
                    None,
                    0,
                    None,
                    None,
                    None,
                    0,
                ],
            ),
        ],
    )
    def test_authentication_manager(
        self, operations: list[str], inputs: list[list[str | int]], expected: list[int | None]
    ):
        result, _ = run_authentication_manager(AuthenticationManager, operations, inputs)
        assert_authentication_manager(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["AuthenticationManager"] + ["generate"] * 1998 + ["countUnexpiredTokens"],
                [[100000000]]
                + [
                    [chr(97 + t // 676) + chr(97 + t // 26 % 26) + chr(97 + t % 26), t]
                    for t in range(1, 1999)
                ]
                + [[5000]],
                [None] * 1999 + [1998],
            ),
            (
                ["AuthenticationManager"] + ["generate"] * 1998 + ["countUnexpiredTokens"],
                [[1000]]
                + [
                    [chr(97 + t // 676) + chr(97 + t // 26 % 26) + chr(97 + t % 26), t]
                    for t in range(1, 1999)
                ]
                + [[5000]],
                [None] * 1999 + [0],
            ),
            (
                ["AuthenticationManager", "generate"] + ["renew"] * 1997 + ["countUnexpiredTokens"],
                [[2], ["a", 1]] + [["a", t] for t in range(2, 1999)] + [[1999]],
                [None] * 1999 + [1],
            ),
        ],
    )
    def test_authentication_manager_near_limits(
        self, operations: list[str], inputs: list[list[str | int]], expected: list[int | None]
    ):
        result, _ = run_authentication_manager(AuthenticationManager, operations, inputs)
        assert_authentication_manager(result, expected)
