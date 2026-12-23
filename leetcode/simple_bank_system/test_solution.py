from typing import Any

import pytest

from leetcode_py import logged_test

from .helpers import assert_bank, run_bank
from .solution import Bank


class TestSimpleBankSystem:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["Bank", "withdraw", "transfer", "deposit", "transfer", "withdraw"],
                [[[10, 100, 20, 50, 30]], [3, 10], [5, 1, 20], [5, 20], [3, 4, 15], [10, 50]],
                [None, True, True, True, False, False],
            ),
            (["Bank"], [[[0]]], [None]),
            (
                ["Bank", "withdraw", "withdraw", "deposit", "withdraw", "withdraw"],
                [[[0]], [1, 0], [1, 1], [1, 1], [1, 1], [1, 1]],
                [None, True, False, True, True, False],
            ),
            (["Bank", "withdraw", "withdraw"], [[[5]], [1, 5], [1, 1]], [None, True, False]),
            (["Bank", "withdraw", "withdraw"], [[[5]], [1, 6], [1, 5]], [None, False, True]),
            (
                ["Bank", "deposit", "withdraw", "transfer", "transfer", "withdraw"],
                [[[5]], [2, 1], [2, 0], [1, 2, 1], [2, 1, 0], [1, 5]],
                [None, False, False, False, False, True],
            ),
            (
                ["Bank", "transfer", "transfer", "withdraw", "withdraw"],
                [[[7]], [1, 1, 7], [1, 1, 8], [1, 7], [1, 1]],
                [None, True, False, True, False],
            ),
            (
                ["Bank", "transfer", "withdraw", "withdraw"],
                [[[10, 0]], [1, 2, 10], [1, 1], [2, 10]],
                [None, True, False, True],
            ),
            (
                ["Bank", "transfer", "withdraw"],
                [[[10, 0]], [1, 3, 5], [1, 10]],
                [None, False, True],
            ),
            (
                ["Bank", "transfer", "withdraw", "withdraw"],
                [[[4, 4]], [2, 1, 5], [1, 4], [2, 4]],
                [None, False, True, True],
            ),
            (
                ["Bank", "transfer", "withdraw", "withdraw", "withdraw"],
                [
                    [[1000000000000, 1000000000000]],
                    [1, 2, 1000000000000],
                    [2, 1000000000000],
                    [2, 1000000000000],
                    [2, 1],
                ],
                [None, True, True, True, False],
            ),
            (
                ["Bank", "deposit", "withdraw", "deposit", "withdraw"],
                [[[1, 2, 3]], [100000, 5], [4, 0], [3, 0], [3, 3]],
                [None, False, False, True, True],
            ),
            (
                [
                    "Bank",
                    "transfer",
                    "transfer",
                    "transfer",
                    "deposit",
                    "transfer",
                    "deposit",
                    "withdraw",
                    "transfer",
                ],
                [
                    [[23, 23, 17]],
                    [2, 4, 4],
                    [4, 3, 29],
                    [2, 4, 11],
                    [3, 30],
                    [1, 4, 8],
                    [3, 14],
                    [1, 25],
                    [1, 3, 21],
                ],
                [None, False, False, False, True, False, True, False, True],
            ),
            (
                [
                    "Bank",
                    "deposit",
                    "transfer",
                    "deposit",
                    "withdraw",
                    "withdraw",
                    "transfer",
                    "deposit",
                    "deposit",
                ],
                [
                    [[3, 28]],
                    [2, 17],
                    [1, 2, 28],
                    [2, 26],
                    [2, 23],
                    [1, 3],
                    [2, 2, 20],
                    [2, 4],
                    [1, 24],
                ],
                [None, True, False, True, True, True, True, True, True],
            ),
            (
                [
                    "Bank",
                    "deposit",
                    "transfer",
                    "deposit",
                    "withdraw",
                    "deposit",
                    "transfer",
                    "withdraw",
                    "deposit",
                ],
                [
                    [[10, 24]],
                    [3, 18],
                    [2, 3, 8],
                    [1, 19],
                    [2, 17],
                    [2, 23],
                    [3, 1, 15],
                    [2, 30],
                    [1, 10],
                ],
                [None, False, False, True, True, True, False, True, True],
            ),
            (
                [
                    "Bank",
                    "deposit",
                    "withdraw",
                    "transfer",
                    "transfer",
                    "transfer",
                    "transfer",
                    "withdraw",
                    "withdraw",
                ],
                [
                    [[24, 6, 16]],
                    [2, 12],
                    [4, 15],
                    [2, 4, 21],
                    [3, 1, 9],
                    [1, 4, 26],
                    [4, 4, 14],
                    [2, 26],
                    [1, 5],
                ],
                [None, True, False, False, True, False, False, False, True],
            ),
        ],
    )
    def test_bank(
        self, operations: list[str], inputs: list[list[Any]], expected: list[bool | None]
    ):
        result, _ = run_bank(Bank, operations, inputs)
        assert_bank(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["Bank"] + ["deposit", "transfer", "withdraw"] * 10000,
                [[[10**12] * 100000]]
                + [[100000, 10**12], [100000, 1, 10**12], [1, 10**12]] * 10000,
                [None] + [True, True, True] * 10000,
            )
        ],
    )
    def test_bank_near_limits(
        self, operations: list[str], inputs: list[list[Any]], expected: list[bool | None]
    ):
        result, _ = run_bank(Bank, operations, inputs)
        assert_bank(result, expected)
