import pytest

from leetcode_py import logged_test

from .helpers import assert_count_points, run_count_points
from .solution import Solution


class TestRingsAndRods:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "rings, expected",
        [
            ("B0B6G0R6R0R6G9", 1),
            ("B0R0G0R9R0B0G0", 1),
            ("G4", 0),
            ("R0", 0),
            ("R5G5", 0),
            ("R5G5B5", 1),
            ("R1R1R1G1G1G1", 0),
            ("R0G1B2", 0),
            ("B9G9R9", 1),
            ("R3G2B1", 0),
            ("R0G0B0R1G1B1", 2),
            ("R0G0B0R1G1B1R2G2B2R3G3B3R4G4B4R5G5B5R6G6B6R7G7B7R8G8B8R9G9B9", 10),
            ("R2R3R2G0B3G1", 0),
            ("R0R0G3G2B1B3G1R0B3G2R2B2", 1),
            ("G1R3B1G2B0B0R3G2B3R3B2R2G1B1B3B3G3R2G0G0", 2),
        ],
    )
    def test_count_points(self, rings: str, expected: int):
        result = run_count_points(Solution, rings)
        assert_count_points(result, expected)

    @pytest.mark.parametrize(
        "rings, expected",
        [
            pytest.param("R0" * 100, 0, id="one-color-one-rod"),
            pytest.param("R7G7B7" * 33 + "R7", 1, id="all-on-one-rod"),
        ],
    )
    def test_count_points_near_limits(self, rings: str, expected: int):
        result = run_count_points(Solution, rings)
        assert_count_points(result, expected)
