import pytest

from leetcode_py import logged_test

from .helpers import assert_equalize_water, run_equalize_water
from .solution import Solution


class TestPourWaterBetweenBucketsToMakeWaterLevelsEqual:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "buckets, loss, expected",
        [
            ([1, 2, 7], 80, 2.0),
            ([2, 4, 6], 50, 3.5),
            ([3, 3, 3, 3], 40, 3.0),
            ([5], 0, 5.0),
            ([0], 99, 0.0),
            ([100000], 99, 100000.0),
            ([0, 100000], 0, 50000.0),
            ([0, 100000], 99, 990.0990099009902),
            ([100000, 0], 50, 33333.333333333336),
            ([0, 0, 0], 10, 0.0),
            ([1, 2, 3, 4, 5], 0, 3.0),
            ([5, 4, 3, 2, 1], 25, 2.823529411764706),
            ([1, 1, 9, 9], 50, 3.6666666666666665),
            ([0, 0, 0, 100000], 1, 24812.03007518797),
            ([7, 1, 7, 1, 7], 33, 4.007481296758105),
            ([18, 9, 11, 19], 39, 13.220496894409937),
            ([974, 778, 9, 230, 858, 592, 411, 337], 49, 433.77814569536423),
            (
                [21933, 9014, 28022, 83314, 20831, 31509, 76764, 33055, 36622, 25794, 7282, 80909],
                79,
                25038.325704225354,
            ),
        ],
    )
    def test_equalize_water(self, buckets: list[int], loss: int, expected: float):
        result = run_equalize_water(Solution, buckets, loss)
        assert_equalize_water(result, expected)

    @pytest.mark.parametrize(
        "buckets, loss, expected",
        [
            ([100000] * 100000, 99, 100000.0),
            ([0, 100000] * 50000, 50, 33333.333333333336),
            (list(range(100000)), 0, 49999.5),
            ([0] * 99999 + [100000], 99, 0.01000009900098011),
        ],
    )
    def test_equalize_water_near_limits(self, buckets: list[int], loss: int, expected: float):
        result = run_equalize_water(Solution, buckets, loss)
        assert_equalize_water(result, expected)
