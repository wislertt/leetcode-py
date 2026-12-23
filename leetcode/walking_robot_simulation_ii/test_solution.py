import pytest

from leetcode_py import logged_test

from .helpers import assert_robot, run_robot
from .solution import Robot


class TestWalkingRobotSimulationII:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                [
                    "Robot",
                    "step",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "step",
                    "step",
                    "getPos",
                    "getDir",
                ],
                [[6, 3], [2], [2], [], [], [2], [1], [4], [], []],
                [None, None, None, [4, 0], "East", None, None, None, [1, 2], "West"],
            ),
            (["Robot", "getPos", "getDir"], [[6, 3], [], []], [None, [0, 0], "East"]),
            (
                [
                    "Robot",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                ],
                [[2, 2], [1], [], [], [1], [], [], [1], [], [], [1], [], []],
                [
                    None,
                    None,
                    [1, 0],
                    "East",
                    None,
                    [1, 1],
                    "North",
                    None,
                    [0, 1],
                    "West",
                    None,
                    [0, 0],
                    "South",
                ],
            ),
            (
                ["Robot", "step", "getPos", "getDir"],
                [[2, 2], [4], [], []],
                [None, None, [0, 0], "South"],
            ),
            (
                ["Robot", "step", "getPos", "getDir", "step", "getPos", "getDir"],
                [[6, 3], [14], [], [], [14], [], []],
                [None, None, [0, 0], "South", None, [0, 0], "South"],
            ),
            (
                ["Robot", "step", "getPos", "getDir", "step", "getPos", "getDir"],
                [[6, 3], [5], [], [], [1], [], []],
                [None, None, [5, 0], "East", None, [5, 1], "North"],
            ),
            (
                ["Robot", "step", "getPos", "getDir", "step", "getPos", "getDir"],
                [[6, 3], [7], [], [], [1], [], []],
                [None, None, [5, 2], "North", None, [4, 2], "West"],
            ),
            (
                [
                    "Robot",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                ],
                [[6, 3], [12], [], [], [1], [], [], [1], [], []],
                [None, None, [0, 2], "West", None, [0, 1], "South", None, [0, 0], "South"],
            ),
            (
                [
                    "Robot",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                ],
                [[2, 100], [1], [], [], [99], [], [], [1], [], []],
                [None, None, [1, 0], "East", None, [1, 99], "North", None, [0, 99], "West"],
            ),
            (
                [
                    "Robot",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                ],
                [[100, 2], [99], [], [], [1], [], [], [100], [], []],
                [None, None, [99, 0], "East", None, [99, 1], "North", None, [0, 0], "South"],
            ),
            (
                ["Robot", "step", "getPos", "getDir"],
                [[100, 100], [100000], [], []],
                [None, None, [89, 99], "West"],
            ),
            (
                ["Robot", "step", "step", "step", "getPos", "getDir"],
                [[3, 3], [8], [8], [8], [], []],
                [None, None, None, None, [0, 0], "South"],
            ),
            (
                [
                    "Robot",
                    "getPos",
                    "getDir",
                    "getPos",
                    "getDir",
                    "step",
                    "step",
                    "step",
                    "step",
                    "step",
                    "getPos",
                    "getDir",
                    "getPos",
                    "getDir",
                ],
                [[4, 7], [], [], [], [], [9], [19], [11], [18], [9], [], [], [], []],
                [
                    None,
                    [0, 0],
                    "East",
                    [0, 0],
                    "East",
                    None,
                    None,
                    None,
                    None,
                    None,
                    [0, 6],
                    "West",
                    [0, 6],
                    "West",
                ],
            ),
            (
                [
                    "Robot",
                    "step",
                    "step",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "step",
                    "getPos",
                    "getDir",
                    "getPos",
                    "getDir",
                    "getPos",
                    "getDir",
                ],
                [[4, 5], [5], [20], [22], [], [], [23], [28], [], [], [], [], [], []],
                [
                    None,
                    None,
                    None,
                    None,
                    [3, 2],
                    "North",
                    None,
                    None,
                    [0, 0],
                    "South",
                    [0, 0],
                    "South",
                    [0, 0],
                    "South",
                ],
            ),
            (
                [
                    "Robot",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "step",
                    "step",
                    "getPos",
                    "getDir",
                    "getPos",
                    "getDir",
                ],
                [[4, 5], [2], [], [], [3], [], [], [8], [26], [3], [], [], [], []],
                [
                    None,
                    None,
                    [2, 0],
                    "East",
                    None,
                    [3, 2],
                    "North",
                    None,
                    None,
                    None,
                    [0, 0],
                    "South",
                    [0, 0],
                    "South",
                ],
            ),
            (
                [
                    "Robot",
                    "step",
                    "step",
                    "getPos",
                    "getDir",
                    "step",
                    "step",
                    "step",
                    "step",
                    "step",
                    "getPos",
                    "getDir",
                ],
                [[4, 2], [30], [13], [], [], [2], [26], [29], [19], [11], [], []],
                [None, None, None, [3, 0], "East", None, None, None, None, None, [2, 0], "East"],
            ),
        ],
    )
    def test_robot(
        self, operations: list[str], inputs: list[list[int]], expected: list[list[int] | str | None]
    ):
        result, _ = run_robot(Robot, operations, inputs)
        assert_robot(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["Robot"] + ["step"] * 9998 + ["getPos", "getDir"],
                [[100, 100]] + [[100000]] * 9998 + [[], []],
                [None] * 9999 + [[99, 89], "North"],
            )
        ],
    )
    def test_robot_near_limits(
        self, operations: list[str], inputs: list[list[int]], expected: list[list[int] | str | None]
    ):
        result, _ = run_robot(Robot, operations, inputs)
        assert_robot(result, expected)
