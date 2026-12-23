import pytest

from leetcode_py import logged_test

from .helpers import assert_kth_largest_value, run_kth_largest_value
from .solution import Solution


class TestFindKthLargestXorCoordinateValue:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "matrix, k, expected",
        [
            ([[5, 2], [1, 6]], 1, 7),
            ([[5, 2], [1, 6]], 2, 5),
            ([[5, 2], [1, 6]], 3, 4),
            ([[5, 2], [1, 6]], 4, 0),
            ([[0]], 1, 0),
            ([[1000000]], 1, 1000000),
            ([[1, 2, 3, 4, 5]], 2, 3),
            ([[9], [8], [7], [6]], 4, 0),
            ([[3, 3], [3, 3]], 2, 0),
            ([[0, 0, 0], [0, 0, 0]], 6, 0),
            ([[10, 9, 5], [2, 0, 4], [1, 0, 9], [3, 4, 8]], 10, 1),
            ([[16, 3, 13, 7], [17, 10, 4, 20], [12, 2, 5, 20]], 3, 19),
            ([[16, 9, 9], [8, 16, 1], [17, 8, 1], [7, 14, 17]], 1, 25),
            (
                [
                    [573205, 551898, 855235, 92547, 190484],
                    [761609, 987443, 17935, 860167, 128015],
                    [240636, 428180, 246599, 908497, 39995],
                    [713116, 969404, 322435, 965321, 504637],
                    [782391, 18732, 558576, 704051, 292277],
                ],
                23,
                54479,
            ),
            ([[8, 5, 16, 10, 3, 17, 11], [20, 19, 14, 18, 10, 14, 20]], 6, 20),
            (
                [
                    [897653, 415918, 499437, 861402],
                    [912029, 265392, 931009, 492462],
                    [736220, 18490, 945997, 104806],
                    [464753, 294782, 868423, 968046],
                    [62058, 820388, 948510, 398936],
                    [365377, 226136, 425959, 569345],
                ],
                10,
                622352,
            ),
        ],
    )
    def test_kth_largest_value(self, matrix: list[list[int]], k: int, expected: int):
        result = run_kth_largest_value(Solution, matrix, k)
        assert_kth_largest_value(result, expected)

    @pytest.mark.parametrize(
        "matrix, k, expected",
        [
            ([[0] * 1000 for _ in range(1000)], 1000000, 0),
            ([[1000000] * 1000 for _ in range(1000)], 250000, 1000000),
            ([[1000000] * 1000 for _ in range(1000)], 250001, 0),
            ([list(range(1000)) for _ in range(1000)], 1, 999),
            ([list(range(i, i + 1000)) for i in range(999001 - 999, 999001 + 1)], 500000, 1704),
            ([list(range(999001, 1000001))], 1000, 3),
        ],
    )
    def test_kth_largest_value_near_limits(self, matrix: list[list[int]], k: int, expected: int):
        result = run_kth_largest_value(Solution, matrix, k)
        assert_kth_largest_value(result, expected)
