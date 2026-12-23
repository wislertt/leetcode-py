import pytest

from leetcode_py import logged_test

from .helpers import assert_get_xor_sum, run_get_xor_sum
from .solution import Solution


class TestFindXorSumOfAllPairsBitwiseAnd:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr1, arr2, expected",
        [
            ([1, 2, 3], [6, 5], 0),
            ([12], [4], 4),
            ([0], [0], 0),
            ([1000000000], [1000000000], 1000000000),
            ([0], [7, 8, 9], 0),
            ([5, 5], [3, 9], 0),
            ([5, 5, 5], [7], 5),
            ([1, 2, 4, 8], [15], 15),
            ([15], [1, 2, 4, 8], 15),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 1),
            ([536870912, 1], [536870913], 536870913),
            ([999999999, 123456789], [987654321], 952107168),
            ([3, 8, 7], [12, 2, 6, 8], 0),
            ([599, 399, 624, 696, 702], [219, 430, 438, 265, 951], 44),
            (
                [507919570, 817384594, 780865867, 344861513, 834320867, 892681698, 881197232],
                [646078907, 711452865, 221565170],
                13650048,
            ),
            (
                [
                    663481837,
                    846033038,
                    829665839,
                    349920877,
                    378341734,
                    460595395,
                    814966193,
                    413826218,
                    220652053,
                ],
                [
                    971293232,
                    443081054,
                    898628925,
                    282699156,
                    127869931,
                    902227918,
                    355313805,
                    588354770,
                    816524681,
                    240187768,
                    383715772,
                ],
                143131264,
            ),
        ],
    )
    def test_get_xor_sum(self, arr1: list[int], arr2: list[int], expected: int):
        result = run_get_xor_sum(Solution, arr1, arr2)
        assert_get_xor_sum(result, expected)

    @pytest.mark.parametrize(
        "arr1, arr2, expected",
        [
            pytest.param([10**9] * 10**5, [10**9] * 10**5, 0, id="same-max"),
            pytest.param(list(range(10**5)), [10**9], 0, id="range-one"),
            pytest.param([10**9] * 99999, list(range(10**5)), 0, id="odd-range"),
            pytest.param(list(range(1, 10**5)), [10**9] * 99999, 0, id="odd-odd"),
        ],
    )
    def test_get_xor_sum_near_limits(self, arr1: list[int], arr2: list[int], expected: int):
        result = run_get_xor_sum(Solution, arr1, arr2)
        assert_get_xor_sum(result, expected)
