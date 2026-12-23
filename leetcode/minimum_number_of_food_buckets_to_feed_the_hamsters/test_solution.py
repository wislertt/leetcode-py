import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_buckets, run_minimum_buckets
from .solution import Solution


class TestMinimumNumberOfFoodBucketsToFeedTheHamsters:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "hamsters, expected",
        [
            ("H..H", 2),
            (".H.H.", 1),
            (".HHH.", -1),
            ("H", -1),
            (".", 0),
            ("H.", 1),
            (".H", 1),
            ("HH", -1),
            ("H.H", 1),
            ("HH.", -1),
            (".HH", -1),
            (".HH.", 2),
            ("......", 0),
            ("H.H.H", 2),
            ("H.H.H.H", 2),
            (".H..H.", 2),
            ("..HH.H..H.", 3),
            ("H..HH.", 3),
            (".H.H.H.H.H.", 3),
        ],
    )
    def test_minimum_buckets(self, hamsters: str, expected: int):
        result = run_minimum_buckets(Solution, hamsters)
        assert_minimum_buckets(result, expected)

    @pytest.mark.parametrize(
        "hamsters, expected",
        [
            pytest.param("." * 100000, 0, id="all-empty"),
            pytest.param("H" * 100000, -1, id="all-hamsters"),
            pytest.param("H." * 50000, 25000, id="alternating-from-hamster"),
            pytest.param(".H" * 50000, 25000, id="alternating-from-empty"),
            pytest.param("H..H" * 25000, 50000, id="repeated-pairs"),
            pytest.param(".H." * 33332 + "HH", -1, id="impossible-at-end"),
        ],
    )
    def test_minimum_buckets_near_limits(self, hamsters: str, expected: int):
        result = run_minimum_buckets(Solution, hamsters)
        assert_minimum_buckets(result, expected)
