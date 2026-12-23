import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_white_tiles, run_minimum_white_tiles
from .solution import Solution


class TestMinimumWhiteTilesAfterCoveringWithCarpets:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "floor, num_carpets, carpet_len, expected",
        [
            ("10110101", 2, 2, 2),
            ("11111", 2, 3, 0),
            ("0", 1, 1, 0),
            ("1", 1, 1, 0),
            ("11", 1, 1, 1),
            ("0000000", 2, 2, 0),
            ("1111111", 2, 3, 1),
            ("1001001001", 3, 1, 1),
            ("1110000111", 2, 3, 0),
            ("0111001110", 1, 3, 3),
            ("1101111011", 2, 4, 2),
            ("101010101010", 3, 3, 0),
            ("11011000111011", 3, 2, 3),
            ("1010101", 1000, 1, 0),
            ("11000101", 2, 2, 1),
            ("0010011011", 3, 2, 0),
            ("00110100", 3, 2, 0),
            ("00110000110", 2, 1, 2),
        ],
    )
    def test_minimum_white_tiles(
        self, floor: str, num_carpets: int, carpet_len: int, expected: int
    ):
        result = run_minimum_white_tiles(Solution, floor, num_carpets, carpet_len)
        assert_minimum_white_tiles(result, expected)

    @pytest.mark.parametrize(
        "floor, num_carpets, carpet_len, expected",
        [
            pytest.param("1" * 1000, 1, 1000, 0, id="one-long-carpet"),
            pytest.param("1" * 1000, 999, 1, 1, id="one-tile-short"),
            pytest.param("1" * 1000, 1000, 1000, 0, id="max-carpets"),
            pytest.param("10" * 500, 250, 2, 250, id="alternating"),
            pytest.param("0" * 999 + "1", 1, 1, 0, id="single-white-at-end"),
            pytest.param(("1" * 10 + "0" * 10) * 50, 25, 10, 250, id="blocks"),
        ],
    )
    def test_minimum_white_tiles_near_limits(
        self, floor: str, num_carpets: int, carpet_len: int, expected: int
    ):
        result = run_minimum_white_tiles(Solution, floor, num_carpets, carpet_len)
        assert_minimum_white_tiles(result, expected)
