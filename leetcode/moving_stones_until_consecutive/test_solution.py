import pytest

from leetcode_py import logged_test

from .helpers import assert_num_moves_stones, run_num_moves_stones
from .solution import Solution


class TestMovingStonesUntilConsecutive:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "a, b, c, expected",
        [
            (1, 2, 5, [1, 2]),
            (4, 3, 2, [0, 0]),
            (3, 5, 1, [1, 2]),
            (1, 2, 3, [0, 0]),
            (98, 100, 99, [0, 0]),
            (1, 2, 4, [1, 1]),
            (1, 3, 4, [1, 1]),
            (1, 3, 5, [1, 2]),
            (1, 4, 7, [2, 4]),
            (7, 1, 4, [2, 4]),
            (1, 3, 100, [1, 97]),
            (100, 98, 1, [1, 97]),
            (1, 2, 100, [1, 97]),
            (99, 1, 100, [1, 97]),
            (1, 50, 100, [2, 97]),
            (100, 1, 4, [2, 97]),
            (10, 30, 20, [2, 18]),
            (42, 17, 63, [2, 44]),
        ],
    )
    def test_num_moves_stones(self, a: int, b: int, c: int, expected: list[int]):
        result = run_num_moves_stones(Solution, a, b, c)
        assert_num_moves_stones(result, expected)
