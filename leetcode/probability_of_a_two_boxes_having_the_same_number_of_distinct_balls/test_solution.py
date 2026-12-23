import pytest

from leetcode_py import logged_test

from .helpers import assert_get_probability, run_get_probability
from .solution import Solution


class TestProbabilityOfATwoBoxesHavingTheSameNumberOfDistinctBalls:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "balls, expected",
        [
            ([1, 1], 1.0),
            ([2, 1, 1], 0.66667),
            ([1, 2, 1, 2], 0.6),
            ([2], 1.0),
            ([6], 1.0),
            ([1, 3], 0.0),
            ([2, 2], 1.0),
            ([3, 3], 1.0),
            ([6, 6], 1.0),
            ([5, 1], 0.0),
            ([3, 2, 1], 0.3),
            ([1, 1, 1, 1], 1.0),
            ([4, 4, 4, 4], 0.82098),
            ([6, 5, 4, 3, 2, 1, 2, 1], 0.25962),
            ([1, 1, 1, 1, 1, 1, 1, 1], 1.0),
            ([6, 6, 6, 6, 6, 6, 6, 6], 0.85571),
        ],
    )
    def test_get_probability(self, balls: list[int], expected: float):
        result = run_get_probability(Solution, balls)
        assert_get_probability(result, expected)
