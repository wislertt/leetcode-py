import pytest

from leetcode_py import logged_test

from .helpers import assert_square_is_white, run_square_is_white
from .solution import Solution


class TestDetermineColorOfAChessboardSquare:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "coordinates, expected",
        [
            ("a1", False),
            ("h3", True),
            ("c7", False),
            ("a2", True),
            ("b1", True),
            ("h1", True),
            ("a8", True),
            ("h8", False),
            ("d4", False),
            ("e4", True),
            ("d5", True),
            ("e5", False),
            ("b2", False),
            ("g6", True),
            ("f3", True),
        ],
    )
    def test_square_is_white(self, coordinates: str, expected: bool):
        result = run_square_is_white(Solution, coordinates)
        assert_square_is_white(result, expected)
