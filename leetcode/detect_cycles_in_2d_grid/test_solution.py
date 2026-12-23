import pytest

from leetcode_py import logged_test

from .helpers import assert_contains_cycle, run_contains_cycle
from .solution import Solution


class TestDetectCyclesIn2DGrid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            (
                [
                    ["a", "a", "a", "a"],
                    ["a", "b", "b", "a"],
                    ["a", "b", "b", "a"],
                    ["a", "a", "a", "a"],
                ],
                True,
            ),
            (
                [
                    ["c", "c", "c", "a"],
                    ["c", "d", "c", "c"],
                    ["c", "c", "e", "c"],
                    ["f", "c", "c", "c"],
                ],
                True,
            ),
            ([["a", "b", "b"], ["b", "z", "b"], ["b", "b", "a"]], False),
            ([["a"]], False),
            ([["a", "a", "a", "a", "a"]], False),
            ([["a"], ["a"], ["a"], ["a"]], False),
            ([["a", "a"], ["a", "a"]], True),
            ([["a", "b"], ["b", "a"]], False),
            ([["a", "a"], ["a", "b"]], False),
            ([["a", "a", "a"], ["a", "b", "a"], ["a", "a", "a"]], True),
            ([["a", "a", "a"], ["a", "b", "a"], ["a", "b", "a"]], False),
            ([["a", "a", "a"], ["a", "a", "b"], ["a", "a", "a"]], True),
            ([["a", "b", "a", "b"], ["b", "a", "b", "a"], ["a", "b", "a", "b"]], False),
            (
                [
                    ["x", "x", "x", "x"],
                    ["x", "y", "y", "x"],
                    ["x", "y", "x", "x"],
                    ["x", "x", "x", "y"],
                ],
                True,
            ),
            ([["a", "a", "b", "b"], ["a", "b", "b", "a"], ["b", "b", "a", "a"]], False),
            (
                [["z", "z", "z", "a", "b"], ["a", "b", "z", "a", "b"], ["a", "b", "z", "z", "z"]],
                False,
            ),
            (
                [["a", "b", "c", "d", "e"], ["f", "b", "b", "g", "h"], ["i", "b", "b", "j", "k"]],
                True,
            ),
            (
                [
                    ["a", "a", "a", "a", "a"],
                    ["b", "b", "b", "b", "a"],
                    ["a", "a", "a", "a", "a"],
                    ["a", "b", "b", "b", "b"],
                    ["a", "a", "a", "a", "a"],
                ],
                False,
            ),
            ([["b", "b", "b", "a"], ["b", "a", "b", "b"], ["b", "b", "b", "b"]], True),
            (
                [
                    ["a", "a", "a", "a", "a"],
                    ["a", "b", "b", "b", "b"],
                    ["a", "a", "a", "b", "b"],
                    ["a", "b", "b", "b", "a"],
                    ["a", "a", "a", "a", "b"],
                ],
                True,
            ),
            (
                [
                    ["a", "b", "b", "b"],
                    ["b", "b", "a", "b"],
                    ["b", "b", "a", "a"],
                    ["b", "b", "a", "b"],
                    ["a", "b", "a", "b"],
                    ["a", "a", "b", "a"],
                ],
                True,
            ),
        ],
    )
    def test_contains_cycle(self, grid: list[list[str]], expected: bool):
        result = run_contains_cycle(Solution, grid)
        assert_contains_cycle(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([["a"] * 500 for _ in range(500)], True),
            ([["ab"[(r + c) % 2] for c in range(500)] for r in range(500)], False),
            (
                [["a" if r == 0 or c % 2 == 0 else "b" for c in range(500)] for r in range(500)],
                False,
            ),
            (
                [
                    [
                        "a" if r in (0, 499) or c in (0, 499) else "bc"[(r + c) % 2]
                        for c in range(500)
                    ]
                    for r in range(500)
                ],
                True,
            ),
        ],
    )
    def test_contains_cycle_near_limits(self, grid: list[list[str]], expected: bool):
        result = run_contains_cycle(Solution, grid)
        assert_contains_cycle(result, expected)
