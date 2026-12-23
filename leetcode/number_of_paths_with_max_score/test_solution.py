import pytest

from leetcode_py import logged_test

from .helpers import assert_paths_with_max_score, run_paths_with_max_score
from .solution import Solution


class TestNumberOfPathsWithMaxScore:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "board, expected",
        [
            (["E23", "2X2", "12S"], [7, 1]),
            (["E12", "1X1", "21S"], [4, 2]),
            (["E11", "XXX", "11S"], [0, 0]),
            (["E1", "1S"], [1, 2]),
            (["EX", "XS"], [0, 1]),
            (["E9", "XS"], [9, 1]),
            (["E3", "7S"], [7, 1]),
            (["E11", "111", "11S"], [3, 6]),
            (["E1X", "1X1", "X1S"], [2, 2]),
            (["E11", "1XX", "1XS"], [0, 0]),
            (["E999", "9XX9", "9XX9", "999S"], [45, 2]),
            (["E862", "1582", "8619", "X47S"], [33, 1]),
            (["E7191", "8X96X", "45745", "48471", "6628S"], [44, 1]),
            (["E1X121", "212X11", "2XXX22", "22X111", "11112X", "X12X1S"], [14, 1]),
            (
                [
                    "E22111X1",
                    "11112211",
                    "1X221112",
                    "X2XXXX11",
                    "X1XX1121",
                    "11212111",
                    "11X12112",
                    "1XX11X1S",
                ],
                [19, 31],
            ),
        ],
    )
    def test_paths_with_max_score(self, board: list[str], expected: list[int]):
        result = run_paths_with_max_score(Solution, board)
        assert_paths_with_max_score(result, expected)

    @pytest.mark.parametrize(
        "board, expected",
        [
            pytest.param(
                ["E" + "1" * 99] + ["1" * 100] * 98 + ["1" * 99 + "S"],
                [197, 690285631],
                id="all-ones",
            ),
            pytest.param(
                ["E" + "9" * 99] + ["9" * 100] * 98 + ["9" * 99 + "S"],
                [1773, 690285631],
                id="all-nines",
            ),
            pytest.param(
                ["E" + "1" * 99]
                + ["1" * 100] * 49
                + ["X" * 100]
                + ["1" * 100] * 48
                + ["1" * 99 + "S"],
                [0, 0],
                id="full-wall",
            ),
        ],
    )
    def test_paths_with_max_score_near_limits(self, board: list[str], expected: list[int]):
        result = run_paths_with_max_score(Solution, board)
        assert_paths_with_max_score(result, expected)
