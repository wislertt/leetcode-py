import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_zig_zag, run_longest_zig_zag
from .solution import Solution


class TestLongestZigzagPathInABinaryTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([1, None, 1, 1, 1, None, None, 1, 1, None, 1, None, None, None, 1], 3),
            ([1, 1, 1, None, 1, None, None, 1, 1, None, 1], 4),
            ([1], 0),
            ([1, 2], 1),
            ([1, None, 2], 1),
            ([1, 2, 3], 1),
            ([1, 2, None, 3], 1),
            ([1, None, 2, None, 3], 1),
            ([1, 2, None, None, 3], 2),
            ([1, None, 2, 3, None, None, 4], 3),
            ([100, 100, 100, 100, 100, 100, 100], 2),
            ([6, 9, 7, 3, None, 2, None, None, 1], 2),
            ([1, None, 34, None, 70, 36, None, 89, 46, None, None, None, 9], 3),
            ([1, 37, 91, None, 34], 2),
            ([1, 96, None, 76, None, 18, 9], 2),
            (
                [
                    1,
                    None,
                    14,
                    84,
                    24,
                    26,
                    68,
                    20,
                    None,
                    None,
                    None,
                    47,
                    None,
                    86,
                    None,
                    69,
                    36,
                    5,
                    76,
                    20,
                    1,
                    58,
                    6,
                    42,
                    69,
                    None,
                    58,
                    None,
                    32,
                    None,
                    35,
                    44,
                    51,
                    41,
                    39,
                    78,
                    25,
                    None,
                    39,
                    None,
                    36,
                ],
                7,
            ),
        ],
    )
    def test_longest_zig_zag(self, root_list: list[int | None], expected: int):
        result = run_longest_zig_zag(Solution, root_list)
        assert_longest_zig_zag(result, expected)

    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([1] + [None, 1, 1, None] * 24999 + [None, 1], 49999),
            ([1] + [None, 100] * 49999, 1),
            ([100] * 50000, 15),
        ],
    )
    def test_longest_zig_zag_near_limits(self, root_list: list[int | None], expected: int):
        result = run_longest_zig_zag(Solution, root_list)
        assert_longest_zig_zag(result, expected)
