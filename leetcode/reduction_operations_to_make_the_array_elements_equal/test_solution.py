import pytest

from leetcode_py import logged_test

from .helpers import assert_reduction_operations, run_reduction_operations
from .solution import Solution


class TestReductionOperationsToMakeTheArrayElementsEqual:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([5, 1, 3], 3),
            ([1, 1, 1], 0),
            ([1, 1, 2, 2, 3], 4),
            ([1], 0),
            ([50000], 0),
            ([1, 2], 1),
            ([2, 1], 1),
            ([1, 50000], 1),
            ([1, 2, 3, 4, 5], 10),
            ([5, 4, 3, 2, 1], 10),
            ([3, 3, 3, 1], 3),
            ([1, 1, 1, 3], 1),
            ([7, 9, 7, 9, 7], 2),
            ([10, 8, 10, 6, 8, 4, 2, 2], 17),
            ([2, 3, 2, 3, 2, 3], 3),
            ([9, 8, 4, 7, 1, 1, 1, 1, 5], 15),
            ([3, 1, 2, 3, 3, 3, 1, 1, 6, 3, 5, 4, 5, 3], 29),
            (
                [
                    4249,
                    1276,
                    7808,
                    18690,
                    42352,
                    44002,
                    41629,
                    7809,
                    48562,
                    40220,
                    2995,
                    9380,
                    29939,
                    36467,
                    7838,
                    48809,
                    5444,
                    16082,
                    12460,
                    6994,
                ],
                190,
            ),
        ],
    )
    def test_reduction_operations(self, nums: list[int], expected: int):
        result = run_reduction_operations(Solution, nums)
        assert_reduction_operations(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            pytest.param(list(range(1, 50001)), 1249975000, id="all-distinct-increasing"),
            pytest.param(list(range(50000, 0, -1)), 1249975000, id="all-distinct-decreasing"),
            pytest.param([50000] * 50000, 0, id="all-equal"),
            pytest.param([1] * 25000 + [50000] * 25000, 25000, id="two-values"),
        ],
    )
    def test_reduction_operations_near_limits(self, nums: list[int], expected: int):
        result = run_reduction_operations(Solution, nums)
        assert_reduction_operations(result, expected)
