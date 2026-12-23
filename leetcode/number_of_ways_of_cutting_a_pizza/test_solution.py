import pytest

from leetcode_py import logged_test

from .helpers import assert_ways, run_ways
from .solution import Solution


class TestNumberOfWaysOfCuttingAPizza:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "pizza, k, expected",
        [
            (["A..", "AAA", "..."], 3, 3),
            (["A..", "AA.", "..."], 3, 1),
            (["A..", "A..", "..."], 1, 1),
            (["."], 1, 0),
            (["A"], 1, 1),
            (["A"], 2, 0),
            (["AA"], 2, 1),
            (["A", "A", "A"], 2, 2),
            (["...", "...", "..."], 1, 0),
            (["...", "...", "..A"], 1, 1),
            (["A.A.A"], 3, 4),
            (["A..A", "...A", "...A"], 2, 5),
            (["...A", ".AAA", ".A..", "AAAA"], 4, 52),
            ([".AA..A", ".A....", "...AA.", "A.....", "..AA.A"], 5, 321),
            (
                [
                    "..A....",
                    ".A.A..A",
                    ".AAA...",
                    ".A.A.A.",
                    "......A",
                    "AA...A.",
                    "AA.AA.A",
                    ".AAA.AA",
                ],
                6,
                8867,
            ),
        ],
    )
    def test_ways(self, pizza: list[str], k: int, expected: int):
        result = run_ways(Solution, pizza, k)
        assert_ways(result, expected)

    @pytest.mark.parametrize(
        "pizza, k, expected",
        [(["A" * 50] * 50, 10, 184014604), (["." * 50] * 49 + ["." * 49 + "A"], 10, 0)],
    )
    def test_ways_near_limits(self, pizza: list[str], k: int, expected: int):
        result = run_ways(Solution, pizza, k)
        assert_ways(result, expected)
