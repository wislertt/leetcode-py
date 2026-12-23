import pytest

from leetcode_py import logged_test

from .helpers import assert_num_moves_stones_ii, run_num_moves_stones_ii
from .solution import Solution


class TestMovingStonesUntilConsecutiveII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "stones, expected",
        [
            ([7, 4, 9], [1, 2]),
            ([6, 5, 4, 3, 10], [2, 3]),
            ([1, 2, 3], [0, 0]),
            ([5, 3, 4, 2, 6], [0, 0]),
            ([1, 2, 5], [2, 2]),
            ([1, 4, 5], [2, 2]),
            ([1, 3, 5], [1, 1]),
            ([1, 2, 4], [1, 1]),
            ([1, 2, 3, 4, 7], [2, 2]),
            ([1, 4, 5, 6, 7], [2, 2]),
            ([1, 2, 3, 5, 6, 10], [1, 4]),
            ([1, 5, 9], [2, 3]),
            ([1, 3, 5, 7, 9, 11], [3, 4]),
            ([1, 2, 9, 10], [2, 6]),
            ([1, 500000000, 1000000000], [2, 499999999]),
            ([1, 2, 1000000000], [2, 999999997]),
            ([1000000000, 999999999, 999999998], [0, 0]),
            ([100, 101, 104, 102, 103, 1000000000], [2, 999999895]),
            ([5, 3, 10, 4, 6], [2, 3]),
            ([5, 1, 13, 10, 6, 11], [3, 6]),
            ([10, 13, 3, 14, 7, 4, 9], [3, 5]),
            ([24, 2, 34, 19, 22, 5, 27, 40], [5, 29]),
            ([458, 594, 518, 640, 512, 422, 981, 579, 46, 272], [8, 701]),
        ],
    )
    def test_num_moves_stones_ii(self, stones: list[int], expected: list[int]):
        result = run_num_moves_stones_ii(Solution, stones)
        assert_num_moves_stones_ii(result, expected)
