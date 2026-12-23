import pytest

from leetcode_py import logged_test

from .helpers import assert_alert_names, run_alert_names
from .solution import Solution


class TestAlertUsingSameKeyCardThreeOrMoreTimesInAOneHourPeriod:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "key_name, key_time, expected",
        [
            (
                ["daniel", "daniel", "daniel", "luis", "luis", "luis", "luis"],
                ["10:00", "10:40", "11:00", "09:00", "11:00", "13:00", "15:00"],
                ["daniel"],
            ),
            (
                ["alice", "alice", "alice", "bob", "bob", "bob", "bob"],
                ["12:01", "12:00", "18:00", "21:00", "21:20", "21:30", "23:00"],
                ["bob"],
            ),
            (["a"], ["00:00"], []),
            (["a", "a"], ["10:00", "10:01"], []),
            (["a", "a", "a"], ["10:00", "10:30", "11:00"], ["a"]),
            (["a", "a", "a"], ["10:00", "10:30", "11:01"], []),
            (["a", "a", "a"], ["22:51", "23:00", "23:52"], []),
            (["a", "a", "a"], ["23:58", "23:59", "00:00"], []),
            (["a", "a", "a"], ["00:00", "00:01", "00:02"], ["a"]),
            (["a", "a", "a"], ["23:57", "23:58", "23:59"], ["a"]),
            (["a", "a", "a"], ["11:00", "10:00", "10:30"], ["a"]),
            (
                ["zed", "zed", "zed", "amy", "amy", "amy"],
                ["08:00", "08:10", "08:20", "09:00", "09:10", "09:20"],
                ["amy", "zed"],
            ),
            (["a", "a", "b"], ["10:00", "10:10", "10:20"], []),
            (
                ["a", "a", "a", "a", "a", "a"],
                ["01:00", "03:00", "05:00", "05:30", "06:00", "09:00"],
                ["a"],
            ),
            (["a", "a", "a", "a", "a"], ["01:00", "01:40", "02:20", "03:00", "03:40"], []),
            (
                ["ab", "ab", "ab", "a", "a", "a"],
                ["12:00", "12:20", "12:40", "12:00", "13:00", "14:00"],
                ["ab"],
            ),
        ],
    )
    def test_alert_names(self, key_name: list[str], key_time: list[str], expected: list[str]):
        result = run_alert_names(Solution, key_name, key_time)
        assert_alert_names(result, expected)

    @pytest.mark.parametrize(
        "key_name, key_time, expected",
        [
            (
                ["a" + chr(97 + i // 37440) + chr(97 + i // 1440 % 26) for i in range(100000)],
                [f"{i % 1440 // 60:02d}:{i % 60:02d}" for i in range(100000)],
                ["a" + chr(97 + k // 26) + chr(97 + k % 26) for k in range(70)],
            ),
            (
                [
                    f"{i // 2:05d}".translate({48 + d: 97 + d for d in range(10)})
                    for i in range(100000)
                ],
                ["10:00", "10:01"] * 50000,
                [],
            ),
        ],
    )
    def test_alert_names_near_limits(
        self, key_name: list[str], key_time: list[str], expected: list[str]
    ):
        result = run_alert_names(Solution, key_name, key_time)
        assert_alert_names(result, expected)
