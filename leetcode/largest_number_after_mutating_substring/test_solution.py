import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_number, run_maximum_number
from .solution import Solution


class TestLargestNumberAfterMutatingSubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, change, expected",
        [
            ("132", [9, 8, 5, 0, 3, 6, 4, 2, 6, 8], "832"),
            ("021", [9, 4, 3, 5, 7, 2, 1, 9, 0, 6], "934"),
            ("5", [1, 4, 7, 5, 3, 2, 5, 6, 9, 4], "5"),
            ("0", [9, 9, 9, 9, 9, 9, 9, 9, 9, 9], "9"),
            ("9", [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], "9"),
            ("12345", [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "12345"),
            ("9999", [1, 2, 3, 4, 5, 6, 7, 8, 9, 9], "9999"),
            ("1111", [1, 2, 3, 4, 5, 6, 7, 8, 9, 9], "2222"),
            ("330", [9, 3, 6, 3, 7, 3, 1, 4, 5, 8], "339"),
            ("214010", [6, 7, 9, 7, 4, 0, 3, 4, 4, 7], "974676"),
            ("9919", [0, 9, 2, 3, 4, 5, 6, 7, 8, 9], "9999"),
            ("19191", [0, 8, 2, 3, 4, 5, 6, 7, 8, 9], "89898"),
            ("1000", [1, 1, 2, 3, 4, 5, 6, 7, 8, 9], "1111"),
            ("313889", [9, 0, 7, 7, 6, 3, 6, 6, 4, 7], "713889"),
            ("64187504", [0, 6, 7, 8, 3, 8, 4, 6, 1, 9], "64687504"),
            ("251268531669", [7, 5, 3, 3, 5, 6, 2, 8, 7, 8], "365368531669"),
            ("1933436342150361", [8, 2, 1, 2, 4, 1, 3, 5, 0, 6], "2933436342150361"),
            ("49603784812228760703", [2, 8, 7, 7, 4, 7, 7, 2, 2, 2], "49727784812228760703"),
        ],
    )
    def test_maximum_number(self, num: str, change: list[int], expected: str):
        result = run_maximum_number(Solution, num, change)
        assert_maximum_number(result, expected)

    @pytest.mark.parametrize(
        "num, change, expected",
        [
            pytest.param(
                "1" * 100000, [1, 2, 3, 4, 5, 6, 7, 8, 9, 9], "2" * 100000, id="all-mutated"
            ),
            pytest.param(
                "1" * 100000, [0, 0, 1, 2, 3, 4, 5, 6, 7, 8], "1" * 100000, id="none-mutated"
            ),
            pytest.param(
                "9" * 99999 + "1",
                [1, 2, 3, 4, 5, 6, 7, 8, 9, 9],
                "9" * 99999 + "2",
                id="last-digit",
            ),
            pytest.param(
                "19" * 50000, [0, 8, 2, 3, 4, 5, 6, 7, 8, 0], "89" + "19" * 49999, id="first-run"
            ),
        ],
    )
    def test_maximum_number_near_limits(self, num: str, change: list[int], expected: str):
        result = run_maximum_number(Solution, num, change)
        assert_maximum_number(result, expected)
