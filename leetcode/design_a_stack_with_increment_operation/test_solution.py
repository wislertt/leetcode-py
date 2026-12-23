import pytest

from leetcode_py import logged_test

from .helpers import assert_custom_stack, run_custom_stack
from .solution import CustomStack


class TestDesignAStackWithIncrementOperation:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                [
                    "CustomStack",
                    "push",
                    "push",
                    "pop",
                    "push",
                    "push",
                    "push",
                    "increment",
                    "increment",
                    "pop",
                    "pop",
                    "pop",
                    "pop",
                ],
                [[3], [1], [2], [], [2], [3], [4], [5, 100], [2, 100], [], [], [], []],
                [None, None, None, 2, None, None, None, None, None, 103, 202, 201, -1],
            ),
            (["CustomStack", "pop"], [[1], []], [None, -1]),
            (
                ["CustomStack", "increment", "push", "pop"],
                [[2], [1, 100], [5], []],
                [None, None, None, 5],
            ),
            (
                ["CustomStack", "push", "push", "pop", "pop"],
                [[1], [7], [8], [], []],
                [None, None, None, 7, -1],
            ),
            (
                ["CustomStack", "push", "push", "push", "increment", "pop", "pop", "pop"],
                [[3], [1], [1], [1], [3, 0], [], [], []],
                [None, None, None, None, None, 1, 1, 1],
            ),
            (
                ["CustomStack", "push", "push", "push", "increment", "pop", "pop", "pop"],
                [[3], [1], [2], [3], [1, 10], [], [], []],
                [None, None, None, None, None, 3, 2, 11],
            ),
            (
                ["CustomStack", "push", "increment", "push", "pop", "pop"],
                [[3], [3], [1000, 100], [4], [], []],
                [None, None, None, None, 4, 103],
            ),
            (
                [
                    "CustomStack",
                    "push",
                    "push",
                    "push",
                    "increment",
                    "pop",
                    "push",
                    "pop",
                    "pop",
                    "pop",
                ],
                [[4], [1], [2], [3], [3, 5], [], [9], [], [], []],
                [None, None, None, None, None, 8, None, 9, 7, 6],
            ),
            (
                ["CustomStack", "push", "increment", "increment", "pop", "pop"],
                [[2], [1000], [1, 100], [1, 100], [], []],
                [None, None, None, None, 1200, -1],
            ),
            (
                [
                    "CustomStack",
                    "push",
                    "push",
                    "increment",
                    "push",
                    "increment",
                    "pop",
                    "increment",
                    "pop",
                    "pop",
                    "pop",
                ],
                [[5], [1], [2], [2, 3], [3], [3, 4], [], [1, 2], [], [], []],
                [None, None, None, None, None, None, 7, None, 9, 10, -1],
            ),
            (
                [
                    "CustomStack",
                    "pop",
                    "push",
                    "push",
                    "push",
                    "push",
                    "push",
                    "pop",
                    "push",
                    "pop",
                ],
                [[5], [], [370], [759], [9], [269], [254], [], [874], []],
                [None, -1, None, None, None, None, None, 254, None, 874],
            ),
            (
                [
                    "CustomStack",
                    "increment",
                    "push",
                    "pop",
                    "increment",
                    "increment",
                    "push",
                    "increment",
                    "increment",
                    "increment",
                    "push",
                ],
                [
                    [5],
                    [1, 91],
                    [854],
                    [],
                    [6, 20],
                    [5, 77],
                    [390],
                    [2, 34],
                    [2, 86],
                    [1, 92],
                    [606],
                ],
                [None, None, None, 854, None, None, None, None, None, None, None],
            ),
            (
                [
                    "CustomStack",
                    "push",
                    "pop",
                    "push",
                    "push",
                    "pop",
                    "increment",
                    "pop",
                    "push",
                    "push",
                ],
                [[4], [391], [], [878], [607], [], [4, 96], [], [173], [595]],
                [None, None, 391, None, None, 607, None, 974, None, None],
            ),
            (
                [
                    "CustomStack",
                    "pop",
                    "push",
                    "push",
                    "push",
                    "pop",
                    "increment",
                    "push",
                    "pop",
                    "increment",
                ],
                [[5], [], [587], [591], [511], [], [7, 41], [279], [], [5, 76]],
                [None, -1, None, None, None, 511, None, None, 279, None],
            ),
            (
                [
                    "CustomStack",
                    "push",
                    "pop",
                    "pop",
                    "pop",
                    "push",
                    "push",
                    "increment",
                    "pop",
                    "push",
                    "increment",
                    "increment",
                    "pop",
                    "push",
                ],
                [
                    [1],
                    [639],
                    [],
                    [],
                    [],
                    [512],
                    [959],
                    [4, 75],
                    [],
                    [407],
                    [4, 51],
                    [3, 94],
                    [],
                    [675],
                ],
                [None, None, 639, -1, -1, None, None, None, 587, None, None, None, 552, None],
            ),
        ],
    )
    def test_custom_stack(
        self, operations: list[str], inputs: list[list[int]], expected: list[int | None]
    ):
        result, _ = run_custom_stack(CustomStack, operations, inputs)
        assert_custom_stack(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["CustomStack"] + ["push"] * 1000 + ["increment"] * 1000 + ["pop"] * 1000,
                [[1000]] + [[i] for i in range(1, 1001)] + [[1000, 100]] * 1000 + [[]] * 1000,
                [None] * 2001 + list(range(101000, 100000, -1)),
            ),
            (
                ["CustomStack"] + ["push"] * 1000 + ["pop"] * 1000,
                [[1]] + [[1000]] * 1000 + [[]] * 1000,
                [None] * 1001 + [1000] + [-1] * 999,
            ),
        ],
    )
    def test_custom_stack_near_limits(
        self, operations: list[str], inputs: list[list[int]], expected: list[int | None]
    ):
        result, _ = run_custom_stack(CustomStack, operations, inputs)
        assert_custom_stack(result, expected)
