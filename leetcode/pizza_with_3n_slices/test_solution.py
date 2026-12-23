import pytest

from leetcode_py import logged_test

from .helpers import assert_max_size_slices, run_max_size_slices
from .solution import Solution


class TestPizzaWith3nSlices:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "slices, expected",
        [
            ([1, 2, 3, 4, 5, 6], 10),
            ([8, 9, 8, 6, 1, 1], 16),
            ([1, 2, 3], 3),
            ([1000, 1, 1], 1000),
            ([5, 5, 5], 5),
            ([1, 1, 1000], 1000),
            ([7, 7, 7, 7, 7, 7], 14),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9], 21),
            ([10, 1, 1, 1, 1, 10], 11),
            ([9, 1, 9, 1, 9, 1, 9, 1, 9], 27),
            ([4, 1, 2, 5, 8, 3, 1, 9, 7], 21),
            ([1, 100, 100, 1, 1, 1], 101),
            ([603, 794, 653, 852, 918, 195], 1712),
            ([186, 338, 633, 19, 161, 105, 439, 651, 860], 1932),
            ([465, 989, 553, 930, 643, 307, 255, 411, 234, 30, 767, 868], 3198),
            ([95, 229, 5, 196, 404, 145, 49, 180, 184, 566, 279, 340], 1539),
        ],
    )
    def test_max_size_slices(self, slices: list[int], expected: int):
        result = run_max_size_slices(Solution, slices)
        assert_max_size_slices(result, expected)

    @pytest.mark.parametrize(
        "slices, expected",
        [([1000] * 498, 166000), ([1, 1000] * 249, 166000), (list(range(1, 499)), 55278)],
    )
    def test_max_size_slices_near_limits(self, slices: list[int], expected: int):
        result = run_max_size_slices(Solution, slices)
        assert_max_size_slices(result, expected)
