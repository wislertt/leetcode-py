import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_population, run_maximum_population
from .solution import Solution


class TestMaximumPopulationYear:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "logs, expected",
        [
            ([[1993, 1999], [2000, 2010]], 1993),
            ([[1950, 1961], [1960, 1971], [1970, 1981]], 1960),
            ([[1950, 1951]], 1950),
            ([[2049, 2050]], 2049),
            ([[1950, 2050]], 1950),
            ([[1950, 1960], [1960, 1970]], 1950),
            ([[1950, 1961], [1960, 1970]], 1960),
            ([[2000, 2001], [1980, 1981]], 1980),
            ([[1990, 2000], [1990, 2000], [1990, 2000]], 1990),
            ([[1950, 2050], [2049, 2050]], 2049),
            ([[1960, 2000], [1970, 1990], [1980, 1985]], 1980),
            ([[1982, 1998], [2013, 2042], [2010, 2035], [2022, 2050], [2047, 2048]], 2022),
            ([[2008, 2026], [2004, 2008], [2034, 2035], [1999, 2050], [2049, 2050]], 2004),
            ([[1973, 2048], [2032, 2040], [2012, 2047], [1990, 2030], [2042, 2045]], 2012),
            ([[1984, 2003], [1963, 1966], [2032, 2048]], 1963),
            ([[2048, 2049], [2019, 2027], [2020, 2044], [1998, 2018]], 2020),
            (
                [
                    [2036, 2045],
                    [1956, 2031],
                    [1982, 2042],
                    [2007, 2034],
                    [2009, 2029],
                    [1976, 2001],
                ],
                2009,
            ),
        ],
    )
    def test_maximum_population(self, logs: list[list[int]], expected: int):
        result = run_maximum_population(Solution, logs)
        assert_maximum_population(result, expected)

    @pytest.mark.parametrize(
        "logs, expected",
        [
            ([[1950, 2050]] * 100, 1950),
            ([[2049, 2050]] * 100, 2049),
            ([[1950, 1951]] * 50 + [[2049, 2050]] * 50, 1950),
            ([[1950 + i, 2050] for i in range(100)], 2049),
        ],
    )
    def test_maximum_population_near_limits(self, logs: list[list[int]], expected: int):
        result = run_maximum_population(Solution, logs)
        assert_maximum_population(result, expected)
