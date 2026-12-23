import pytest

from leetcode_py import logged_test

from .helpers import assert_can_mouse_win, run_can_mouse_win
from .solution import Solution


class TestCatAndMouseII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, cat_jump, mouse_jump, expected",
        [
            (["####F", "#C...", "M...."], 1, 2, True),
            (["M.C...F"], 1, 4, True),
            (["M.C...F"], 1, 3, False),
            (["MFC"], 1, 1, True),
            (["CFM"], 8, 1, True),
            (["CMF"], 1, 1, True),
            (["MCF"], 1, 1, False),
            (["M", "F", "C"], 1, 1, True),
            (["M#F", "..#", "C.."], 1, 1, False),
            (["M#F", "###", "C.."], 8, 8, False),
            (["C#MF"], 1, 1, True),
            (
                [
                    "M.......",
                    "........",
                    "........",
                    "........",
                    "........",
                    "........",
                    "........",
                    "......CF",
                ],
                1,
                8,
                False,
            ),
            (
                [
                    "M......F",
                    "........",
                    "........",
                    "........",
                    "........",
                    "........",
                    "........",
                    "C.......",
                ],
                1,
                8,
                True,
            ),
            (
                [
                    "C......F",
                    "........",
                    "........",
                    "........",
                    "........",
                    "........",
                    "........",
                    "M.......",
                ],
                8,
                1,
                False,
            ),
            (["M.F", "C..", "#.."], 2, 1, True),
            (["...#.", ".M..F", "..#..", ".C.##"], 2, 1, False),
            (["F....", "#....", "...MC", ".#...", "....."], 1, 4, True),
            (["....#.#", "..#..#.", "C...#M.", "#.#.#..", "##.#...", "#F.#.#."], 2, 3, False),
            (
                [
                    "...##C..",
                    "..##....",
                    "......M.",
                    "#.#.#..#",
                    "........",
                    ".....#..",
                    ".F..##..",
                    "......#.",
                ],
                3,
                3,
                True,
            ),
            (
                [
                    "..#.....",
                    "...##...",
                    "#.......",
                    "...#....",
                    ".#.#.#..",
                    "........",
                    ".C.....F",
                    ".M..#...",
                ],
                2,
                3,
                False,
            ),
        ],
    )
    def test_can_mouse_win(self, grid: list[str], cat_jump: int, mouse_jump: int, expected: bool):
        result = run_can_mouse_win(Solution, grid, cat_jump, mouse_jump)
        assert_can_mouse_win(result, expected)
