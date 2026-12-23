import pytest

from leetcode_py import logged_test

from .helpers import assert_reformat_date, run_reformat_date
from .solution import Solution


class TestReformatDate:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "date, expected",
        [
            ("20th Oct 2052", "2052-10-20"),
            ("6th Jun 1933", "1933-06-06"),
            ("26th May 1960", "1960-05-26"),
            ("1st Jan 1900", "1900-01-01"),
            ("31st Dec 2100", "2100-12-31"),
            ("2nd Feb 2000", "2000-02-02"),
            ("3rd Mar 1999", "1999-03-03"),
            ("4th Apr 2004", "2004-04-04"),
            ("11th Jul 1911", "1911-07-11"),
            ("12th Aug 1912", "1912-08-12"),
            ("13th Sep 1913", "1913-09-13"),
            ("21st Nov 2021", "2021-11-21"),
            ("22nd Jan 2022", "2022-01-22"),
            ("23rd Feb 2023", "2023-02-23"),
            ("29th Feb 2096", "2096-02-29"),
            ("30th Apr 1975", "1975-04-30"),
        ],
    )
    def test_reformat_date(self, date: str, expected: str):
        result = run_reformat_date(Solution, date)
        assert_reformat_date(result, expected)
