import pytest

from leetcode_py import logged_test

from .helpers import assert_get_all_elements, run_get_all_elements
from .solution import Solution


class TestAllElementsInTwoBinarySearchTrees:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root1_list, root2_list, expected",
        [
            ([2, 1, 4], [1, 0, 3], [0, 1, 1, 2, 3, 4]),
            ([1, None, 8], [8, 1], [1, 1, 8, 8]),
            ([], [], []),
            ([], [5, 1, 7, 0, 2], [0, 1, 2, 5, 7]),
            ([3], [], [3]),
            ([1], [1], [1, 1]),
            ([-100000], [100000], [-100000, 100000]),
            ([3, 2, None, 1], [4, None, 5, None, 6], [1, 2, 3, 4, 5, 6]),
            ([10, 5, 15], [30, 20, 40], [5, 10, 15, 20, 30, 40]),
            ([2, 2, 2], [2, None, 2], [2, 2, 2, 2, 2]),
            (
                [-10, None, 10, 5, None, -4],
                [6, 5, 10, 2, None, None, 17, -14],
                [-14, -10, -4, 2, 5, 5, 6, 10, 10, 17],
            ),
            (
                [-15, None, -3, -12, 16, None, -12, None, 16, None, -12],
                [15, None, 19, None, 20],
                [-15, -12, -12, -12, -3, 15, 16, 16, 19, 20],
            ),
            (
                [-19, None, 6, -3, 8, None, 0, None, 14, -3, 1, 9],
                [16, 5, 17, 2, 12, None, 17, -17, None, None, 12, None, None, None, -10],
                [-19, -17, -10, -3, -3, 0, 1, 2, 5, 6, 8, 9, 12, 12, 14, 16, 17, 17],
            ),
            (
                [
                    0,
                    -8,
                    1,
                    -9,
                    None,
                    None,
                    10,
                    None,
                    None,
                    9,
                    15,
                    4,
                    None,
                    11,
                    16,
                    None,
                    6,
                    None,
                    None,
                    None,
                    None,
                    None,
                    8,
                ],
                [-16, -18, -13, None, None, None, 11, -10, None, -12, 0, None, None, None, 4],
                [-18, -16, -13, -12, -10, -9, -8, 0, 0, 1, 4, 4, 6, 8, 9, 10, 11, 11, 15, 16],
            ),
        ],
    )
    def test_get_all_elements(
        self, root1_list: list[int | None], root2_list: list[int | None], expected: list[int]
    ):
        result = run_get_all_elements(Solution, root1_list, root2_list)
        assert_get_all_elements(result, expected)

    @pytest.mark.parametrize(
        "root1_list, root2_list, expected",
        [
            (
                [v for i in range(5000) for v in (None, i)][1:],
                [0, *(v for i in range(1, 5000) for v in (-i, None))],
                sorted([*range(5000), *range(-4999, 1)]),
            ),
            ([v for i in range(5000) for v in (None, i)][1:], [], list(range(5000))),
        ],
    )
    def test_get_all_elements_near_limits(
        self, root1_list: list[int | None], root2_list: list[int | None], expected: list[int]
    ):
        result = run_get_all_elements(Solution, root1_list, root2_list)
        assert_get_all_elements(result, expected)
