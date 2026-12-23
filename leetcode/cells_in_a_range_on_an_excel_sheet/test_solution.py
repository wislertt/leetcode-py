import pytest

from leetcode_py import logged_test

from .helpers import assert_cells_in_range, run_cells_in_range
from .solution import Solution


class TestCellsInARangeOnAnExcelSheet:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("K1:L2", ["K1", "K2", "L1", "L2"]),
            ("A1:F1", ["A1", "B1", "C1", "D1", "E1", "F1"]),
            ("A1:A1", ["A1"]),
            ("Z9:Z9", ["Z9"]),
            ("A1:B1", ["A1", "B1"]),
            ("C3:C7", ["C3", "C4", "C5", "C6", "C7"]),
            ("Y8:Z9", ["Y8", "Y9", "Z8", "Z9"]),
            ("B2:D4", ["B2", "B3", "B4", "C2", "C3", "C4", "D2", "D3", "D4"]),
            ("M5:P5", ["M5", "N5", "O5", "P5"]),
            ("A1:C3", ["A1", "A2", "A3", "B1", "B2", "B3", "C1", "C2", "C3"]),
            ("X1:Z2", ["X1", "X2", "Y1", "Y2", "Z1", "Z2"]),
            ("H9:J9", ["H9", "I9", "J9"]),
        ],
    )
    def test_cells_in_range(self, s: str, expected: list[str]):
        result = run_cells_in_range(Solution, s)
        assert_cells_in_range(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            ("A1:Z9", [f"{c}{r}" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for r in range(1, 10)]),
            ("A1:Z1", [f"{c}1" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]),
            ("A1:A9", [f"A{r}" for r in range(1, 10)]),
        ],
    )
    def test_cells_in_range_near_limits(self, s: str, expected: list[str]):
        result = run_cells_in_range(Solution, s)
        assert_cells_in_range(result, expected)
