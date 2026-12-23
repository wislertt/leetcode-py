import pytest

from leetcode_py import logged_test

from .helpers import assert_delete_middle, run_delete_middle
from .solution import Solution


class TestDeleteTheMiddleNodeOfALinkedList:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "head_list, expected",
        [
            ([1, 3, 4, 7, 1, 2, 6], [1, 3, 4, 1, 2, 6]),
            ([1, 2, 3, 4], [1, 2, 4]),
            ([2, 1], [2]),
            ([1], []),
            ([100000], []),
            ([1, 2, 3], [1, 3]),
            ([1, 2, 3, 4, 5], [1, 2, 4, 5]),
            ([5, 5, 5, 5], [5, 5, 5]),
            ([1, 100000, 1], [1, 1]),
            ([9, 8, 7, 6, 5, 4], [9, 8, 7, 5, 4]),
            (
                [73446, 36244, 64456, 24413, 28096, 16207, 46890, 73386],
                [73446, 36244, 64456, 24413, 16207, 46890, 73386],
            ),
            (
                [89835, 94719, 90065, 42438, 76819, 38948, 62429, 66234, 60753],
                [89835, 94719, 90065, 42438, 38948, 62429, 66234, 60753],
            ),
            (
                [
                    54538,
                    59084,
                    76725,
                    86786,
                    32541,
                    60709,
                    61627,
                    97131,
                    98317,
                    82425,
                    30952,
                    29386,
                ],
                [54538, 59084, 76725, 86786, 32541, 60709, 97131, 98317, 82425, 30952, 29386],
            ),
            (
                [
                    32028,
                    99315,
                    42531,
                    73564,
                    34407,
                    33713,
                    8881,
                    46496,
                    6043,
                    57206,
                    48407,
                    82717,
                    39822,
                    82937,
                    39862,
                ],
                [
                    32028,
                    99315,
                    42531,
                    73564,
                    34407,
                    33713,
                    8881,
                    6043,
                    57206,
                    48407,
                    82717,
                    39822,
                    82937,
                    39862,
                ],
            ),
        ],
    )
    def test_delete_middle(self, head_list: list[int], expected: list[int]):
        result = run_delete_middle(Solution, head_list)
        assert_delete_middle(result, expected)

    @pytest.mark.parametrize(
        "head_list, expected",
        [
            pytest.param(
                *(list(range(1, 100001)), [*range(1, 50001), *range(50002, 100001)]), id="even"
            ),
            pytest.param(*([100000] * 99999, [100000] * 99998), id="odd"),
        ],
    )
    def test_delete_middle_near_limits(self, head_list: list[int], expected: list[int]):
        result = run_delete_middle(Solution, head_list)
        assert_delete_middle(result, expected)
