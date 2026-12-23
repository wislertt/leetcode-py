from typing import Any

import pytest

from leetcode_py import logged_test

from .helpers import assert_cashier, run_cashier
from .solution import Cashier


class TestApplyDiscountEveryNOrders:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                [
                    "Cashier",
                    "getBill",
                    "getBill",
                    "getBill",
                    "getBill",
                    "getBill",
                    "getBill",
                    "getBill",
                ],
                [
                    [3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100]],
                    [[1, 2], [1, 2]],
                    [[3, 7], [10, 10]],
                    [[1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]],
                    [[4], [10]],
                    [[7, 3], [10, 10]],
                    [[7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]],
                    [[2, 3, 5], [5, 3, 2]],
                ],
                [None, 500.0, 4000.0, 800.0, 4000.0, 4000.0, 7350.0, 2500.0],
            ),
            (["Cashier", "getBill"], [[1, 0, [1], [1]], [[1], [1]]], [None, 1.0]),
            (
                ["Cashier", "getBill", "getBill"],
                [[1, 100, [5], [100]], [[5], [3]], [[5], [1]]],
                [None, 0.0, 0.0],
            ),
            (["Cashier", "getBill"], [[1, 50, [200], [1000]], [[200], [1000]]], [None, 500000.0]),
            (
                ["Cashier", "getBill", "getBill", "getBill", "getBill"],
                [
                    [2, 33, [1, 2], [7, 11]],
                    [[1], [1]],
                    [[2], [1]],
                    [[1, 2], [1, 1]],
                    [[2, 1], [3, 3]],
                ],
                [None, 7.0, 7.37, 18.0, 36.18],
            ),
            (
                ["Cashier", "getBill", "getBill"],
                [[10000, 99, [1], [1000]], [[1], [1000]], [[1], [1]]],
                [None, 1000000.0, 1000.0],
            ),
            (
                ["Cashier", "getBill", "getBill", "getBill"],
                [[3, 1, [10, 20], [1, 1]], [[10], [1]], [[20], [1]], [[10, 20], [1, 2]]],
                [None, 1.0, 1.0, 2.97],
            ),
            (
                ["Cashier", "getBill", "getBill", "getBill", "getBill"],
                [[2, 10, [9, 4, 7], [13, 17, 19]], [[7], [2]], [[7], [2]], [[7], [2]], [[7], [2]]],
                [None, 38.0, 34.2, 38.0, 34.2],
            ),
            (
                ["Cashier", "getBill", "getBill"],
                [[5, 20, [1, 2, 3], [5, 5, 5]], [[1, 2, 3], [1, 2, 3]], [[3], [1]]],
                [None, 30.0, 5.0],
            ),
            (
                ["Cashier", "getBill", "getBill", "getBill"],
                [
                    [3, 94, [109, 101, 38, 51], [753, 371, 941, 213]],
                    [[38, 109, 51, 101], [16, 14, 7, 7]],
                    [[109, 101], [11, 7]],
                    [[101, 109, 38, 51], [1, 5, 8, 13]],
                ],
                [None, 29686.0, 10880.0, 865.98],
            ),
            (
                ["Cashier", "getBill", "getBill", "getBill", "getBill", "getBill", "getBill"],
                [
                    [2, 4, [78, 104, 80, 64], [223, 826, 86, 77]],
                    [[104, 78, 64, 80], [7, 7, 9, 16]],
                    [[80, 78, 104, 64], [20, 15, 9, 16]],
                    [[104, 78], [18, 19]],
                    [[78], [2]],
                    [[80, 104], [7, 10]],
                    [[64], [5]],
                ],
                [None, 9412.0, 13181.76, 19105.0, 428.16, 8862.0, 369.6],
            ),
            (
                ["Cashier", "getBill", "getBill", "getBill"],
                [
                    [1, 9, [20, 24, 95], [690, 900, 605]],
                    [[20, 24, 95], [16, 17, 11]],
                    [[24], [10]],
                    [[20, 24, 95], [8, 19, 1]],
                ],
                [None, 30025.45, 8190.0, 21134.75],
            ),
            (
                ["Cashier", "getBill", "getBill", "getBill", "getBill", "getBill", "getBill"],
                [
                    [3, 16, [86, 64, 180], [681, 254, 773]],
                    [[64, 86, 180], [4, 5, 18]],
                    [[180], [15]],
                    [[86, 64], [4, 12]],
                    [[64, 86, 180], [16, 8, 17]],
                    [[64], [9]],
                    [[64], [6]],
                ],
                [None, 18335.0, 11595.0, 4848.48, 22653.0, 2286.0, 1280.16],
            ),
            (
                ["Cashier", "getBill", "getBill", "getBill"],
                [
                    [2, 64, [180, 64, 41], [680, 9, 285]],
                    [[64], [17]],
                    [[41, 64, 180], [8, 7, 7]],
                    [[180], [4]],
                ],
                [None, 153.0, 2557.08, 2720.0],
            ),
            (
                ["Cashier", "getBill", "getBill", "getBill", "getBill", "getBill"],
                [
                    [3, 83, [134, 163, 106], [357, 92, 568]],
                    [[106, 134], [20, 4]],
                    [[134, 163, 106], [14, 9, 10]],
                    [[134, 163], [8, 9]],
                    [[134, 163], [5, 8]],
                    [[134, 163, 106], [16, 2, 20]],
                ],
                [None, 12788.0, 11506.0, 626.28, 2521.0, 17256.0],
            ),
        ],
    )
    def test_cashier(
        self, operations: list[str], inputs: list[list[Any]], expected: list[float | None]
    ):
        result, _ = run_cashier(Cashier, operations, inputs)
        assert_cashier(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["Cashier", *["getBill"] * 1000],
                [
                    [1000, 100, list(range(1, 201)), [1000] * 200],
                    *[[list(range(1, 201)), [1000] * 200]] * 1000,
                ],
                [None, *[200000000.0] * 999, 0.0],
            )
        ],
    )
    def test_cashier_near_limits(
        self, operations: list[str], inputs: list[list[Any]], expected: list[float | None]
    ):
        result, _ = run_cashier(Cashier, operations, inputs)
        assert_cashier(result, expected)
