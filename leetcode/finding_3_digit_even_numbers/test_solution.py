import pytest

from leetcode_py import logged_test

from .helpers import assert_find_even_numbers, run_find_even_numbers
from .solution import Solution


class TestFindingThreeDigitEvenNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "digits, expected",
        [
            ([2, 1, 3, 0], [102, 120, 130, 132, 210, 230, 302, 310, 312, 320]),
            ([2, 2, 8, 8, 2], [222, 228, 282, 288, 822, 828, 882]),
            ([3, 7, 5], []),
            ([0, 0, 0], []),
            ([0, 0, 2], [200]),
            ([1, 0, 0], [100]),
            ([2, 2, 2], [222]),
            ([1, 3, 5], []),
            ([1, 1, 2], [112]),
            ([9, 9, 9], []),
            ([8, 6, 4], [468, 486, 648, 684, 846, 864]),
            (
                [0, 1, 2, 3, 4],
                [
                    102,
                    104,
                    120,
                    124,
                    130,
                    132,
                    134,
                    140,
                    142,
                    204,
                    210,
                    214,
                    230,
                    234,
                    240,
                    302,
                    304,
                    310,
                    312,
                    314,
                    320,
                    324,
                    340,
                    342,
                    402,
                    410,
                    412,
                    420,
                    430,
                    432,
                ],
            ),
            ([5, 5, 5, 0], [550]),
            ([1, 2, 3], [132, 312]),
            ([0, 4, 0, 6], [400, 406, 460, 600, 604, 640]),
            ([2, 9, 5, 9, 1], [152, 192, 512, 592, 912, 952, 992]),
            (
                [5, 4, 7, 3, 5, 2],
                [
                    234,
                    254,
                    274,
                    324,
                    342,
                    352,
                    354,
                    372,
                    374,
                    432,
                    452,
                    472,
                    524,
                    532,
                    534,
                    542,
                    552,
                    554,
                    572,
                    574,
                    724,
                    732,
                    734,
                    742,
                    752,
                    754,
                ],
            ),
        ],
    )
    def test_find_even_numbers(self, digits: list[int], expected: list[int]):
        result = run_find_even_numbers(Solution, digits)
        assert_find_even_numbers(result, expected)

    @pytest.mark.parametrize(
        "digits, expected",
        [
            ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9] * 10, list(range(100, 1000, 2))),
            ([0] * 100, []),
            ([8] * 100, [888]),
        ],
    )
    def test_find_even_numbers_near_limits(self, digits: list[int], expected: list[int]):
        result = run_find_even_numbers(Solution, digits)
        assert_find_even_numbers(result, expected)
