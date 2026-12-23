import pytest

from leetcode_py import logged_test

from .helpers import assert_max_product, run_max_product
from .solution import Solution


class TestMaximumProductOfSplittedBinaryTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([1, 2, 3, 4, 5, 6], 110),
            ([1, None, 2, 3, 4, None, None, 5, 6], 90),
            ([1, 1], 1),
            ([1, None, 1], 1),
            ([10000, 10000], 100000000),
            ([2, 3, 9, 10, 7, 8, 6, 5, 4, 11, 1], 1025),
            ([5, 5, 5], 50),
            ([1, 2, 3], 9),
            ([10, 1, None, 1, None, 1], 30),
            ([1, 10000, 1], 20000),
            ([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5], 468),
            ([1, None, 2, None, 3, None, 4, None, 5], 54),
            ([81, None, 6, None, 86, 26, 27, 92, 46, 57], 42148),
            ([50, 21, 85, None, 1, 32, None, 69, 67, 24, 20, 29, 66, 36, 13], 65192),
            (
                [
                    41,
                    None,
                    88,
                    16,
                    None,
                    74,
                    44,
                    3,
                    82,
                    70,
                    81,
                    None,
                    45,
                    77,
                    88,
                    None,
                    None,
                    None,
                    93,
                    44,
                    None,
                    21,
                    29,
                    67,
                    85,
                    None,
                    None,
                    7,
                    67,
                    55,
                ],
                339192,
            ),
        ],
    )
    def test_max_product(self, root_list: list[int | None], expected: int):
        result = run_max_product(Solution, root_list)
        assert_max_product(result, expected)

    @pytest.mark.parametrize(
        "root_list, expected",
        [
            pytest.param([10000] * 50000, 704728410, id="max-complete"),
            pytest.param([10000] + [None, 10000] * 49999, 562500007, id="max-chain"),
            pytest.param([1] * 50000, 564673711, id="ones-complete"),
        ],
    )
    def test_max_product_near_limits(self, root_list: list[int | None], expected: int):
        result = run_max_product(Solution, root_list)
        assert_max_product(result, expected)
