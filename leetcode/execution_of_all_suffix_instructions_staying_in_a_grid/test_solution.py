import pytest

from leetcode_py import logged_test

from .helpers import assert_execute_instructions, run_execute_instructions
from .solution import Solution


class TestExecutionOfAllSuffixInstructionsStayingInAGrid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, start_pos, s, expected",
        [
            (3, [0, 1], "RRDDLU", [1, 5, 4, 3, 1, 0]),
            (2, [1, 1], "LURD", [4, 1, 0, 0]),
            (1, [0, 0], "LRUD", [0, 0, 0, 0]),
            (1, [0, 0], "L", [0]),
            (2, [0, 0], "R", [1]),
            (2, [0, 0], "L", [0]),
            (3, [1, 1], "UUUU", [1, 1, 1, 1]),
            (3, [1, 1], "LRLRLR", [6, 5, 4, 3, 2, 1]),
            (3, [2, 2], "LLUURRDD", [8, 4, 2, 1, 0, 0, 0, 0]),
            (5, [2, 2], "UDUDLRLR", [8, 7, 6, 5, 4, 3, 2, 1]),
            (500, [499, 0], "URURUR", [6, 5, 4, 3, 2, 1]),
            (500, [0, 499], "RULDLD", [0, 0, 4, 3, 2, 1]),
            (4, [3, 1], "LRRRRRUU", [4, 2, 2, 2, 4, 3, 2, 1]),
            (3, [1, 2], "DUULDLRDUURU", [11, 1, 9, 4, 3, 5, 0, 3, 1, 1, 0, 1]),
            (4, [0, 1], "LUDULLDRLLRDUDDR", [1, 0, 3, 0, 1, 4, 10, 9, 1, 7, 6, 5, 0, 3, 2, 1]),
            (
                2,
                [0, 1],
                "DULRRURLLLULLDULDRLU",
                [4, 0, 2, 0, 0, 0, 0, 1, 1, 1, 0, 1, 3, 7, 0, 5, 1, 0, 1, 0],
            ),
        ],
    )
    def test_execute_instructions(self, n: int, start_pos: list[int], s: str, expected: list[int]):
        result = run_execute_instructions(Solution, n, start_pos, s)
        assert_execute_instructions(result, expected)

    @pytest.mark.parametrize(
        "n, start_pos, s, expected",
        [
            (500, [0, 0], "R" * 500, [min(499, 500 - i) for i in range(500)]),
            (500, [499, 499], "LR" * 250, [0 if i % 2 else 500 - i for i in range(500)]),
            (500, [0, 0], "U" * 500, [0] * 500),
            (1, [0, 0], "D" * 500, [0] * 500),
            (500, [0, 0], "D" * 499 + "U", [*range(500, 1, -1), 0]),
        ],
    )
    def test_execute_instructions_near_limits(
        self, n: int, start_pos: list[int], s: str, expected: list[int]
    ):
        result = run_execute_instructions(Solution, n, start_pos, s)
        assert_execute_instructions(result, expected)
