import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_ways, run_number_of_ways
from .solution import Solution


class TestNumberOfWaysToSelectBuildings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("001101", 6),
            ("11100", 0),
            ("000", 0),
            ("111", 0),
            ("010", 1),
            ("101", 1),
            ("001", 0),
            ("110", 0),
            ("0101", 2),
            ("00011100", 18),
            ("0101010101", 40),
            ("1111100000", 0),
            ("0100100", 12),
            ("001110010111", 58),
            ("00001110010111011000", 316),
            ("0001010010101111011100100000000011100001", 2494),
        ],
    )
    def test_number_of_ways(self, s: str, expected: int):
        result = run_number_of_ways(Solution, s)
        assert_number_of_ways(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("01" * 50000, 41666666650000, id="alternating"),
            pytest.param("0" * 100000, 0, id="all-zeros"),
            pytest.param("0" * 50000 + "1" * 50000, 0, id="two-blocks"),
            pytest.param(
                "0" * 33333 + "1" * 33334 + "0" * 33333, 37037037025926, id="three-blocks"
            ),
            pytest.param("0" * 49999 + "1" + "0" * 50000, 2499950000, id="single-restaurant"),
        ],
    )
    def test_number_of_ways_near_limits(self, s: str, expected: int):
        result = run_number_of_ways(Solution, s)
        assert_number_of_ways(result, expected)
