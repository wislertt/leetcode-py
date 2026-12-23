import pytest

from leetcode_py import logged_test

from .helpers import assert_bad_sensor, run_bad_sensor
from .solution import Solution


class TestFaultySensor:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "sensor1, sensor2, expected",
        [
            ([2, 3, 4, 5], [2, 1, 3, 4], 1),
            ([2, 2, 2, 2, 2], [2, 2, 2, 2, 5], -1),
            ([2, 3, 2, 2, 3, 2], [2, 3, 2, 3, 2, 7], 2),
            ([1], [1], -1),
            ([1], [100], -1),
            ([1, 2, 3], [1, 2, 3], -1),
            ([2, 9], [1, 2], 1),
            ([1, 2], [2, 9], 2),
            ([1, 2], [1, 3], -1),
            ([1, 2, 3, 4, 5], [1, 2, 4, 5, 7], 2),
            ([1, 2, 4, 5, 7], [1, 2, 3, 4, 5], 1),
            ([1, 2, 1, 2], [2, 1, 2, 3], 2),
            ([5, 5, 6, 7, 8], [5, 6, 7, 8, 8], 2),
            ([4, 3, 4, 1, 1, 2], [4, 4, 3, 4, 1, 1], 1),
            ([3, 2, 3, 3, 2, 2, 3, 3, 2], [3, 2, 3, 3, 2, 3, 3, 2, 1], 2),
            ([1, 1, 1, 1, 1, 3, 2, 4], [1, 1, 1, 1, 1, 2, 3, 2], 1),
            ([1, 3, 3, 2, 3, 3], [3, 3, 2, 3, 3, 4], 2),
        ],
    )
    def test_bad_sensor(self, sensor1: list[int], sensor2: list[int], expected: int):
        result = run_bad_sensor(Solution, sensor1, sensor2)
        assert_bad_sensor(result, expected)

    @pytest.mark.parametrize(
        "sensor1, sensor2, expected",
        [
            (list(range(1, 101)), [*range(2, 101), 100], 2),
            ([*range(2, 101), 100], list(range(1, 101)), 1),
            ([100] * 100, [100] * 100, -1),
            ([100] * 100, [100] * 99 + [1], -1),
        ],
    )
    def test_bad_sensor_near_limits(self, sensor1: list[int], sensor2: list[int], expected: int):
        result = run_bad_sensor(Solution, sensor1, sensor2)
        assert_bad_sensor(result, expected)
