import pytest

from leetcode_py import logged_test

from .helpers import assert_people_indexes, run_people_indexes
from .solution import Solution


class TestPeopleWhoseListOfFavoriteCompaniesIsNotASubsetOfAnotherList:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "favorite_companies, expected",
        [
            (
                [
                    ["leetcode", "google", "facebook"],
                    ["google", "microsoft"],
                    ["google", "facebook"],
                    ["google"],
                    ["amazon"],
                ],
                [0, 1, 4],
            ),
            (
                [
                    ["leetcode", "google", "facebook"],
                    ["leetcode", "amazon"],
                    ["facebook", "google"],
                ],
                [0, 1],
            ),
            ([["leetcode"], ["google"], ["facebook"], ["amazon"]], [0, 1, 2, 3]),
            ([["a"]], [0]),
            ([["a"], ["a", "b"]], [1]),
            ([["a", "b"], ["b"]], [0]),
            ([["a"], ["a", "b"], ["a", "b", "c"], ["a", "b", "c", "d"]], [3]),
            ([["a", "b"], ["b", "c"], ["c", "a"]], [0, 1, 2]),
            ([["a", "b"], ["c", "d"], ["a", "c"], ["a", "b", "c", "d"]], [3]),
            (
                [
                    ["zzzzzzzzzzzzzzzzzzzz"],
                    ["zzzzzzzzzzzzzzzzzzz"],
                    ["zzzzzzzzzzzzzzzzzzzz", "zzzzzzzzzzzzzzzzzzz"],
                ],
                [2],
            ),
            ([["ab", "c"], ["a", "bc"], ["abc"]], [0, 1, 2]),
            (
                [
                    ["d", "a", "b"],
                    ["e", "c", "d", "a"],
                    ["e", "a"],
                    ["b", "d", "c"],
                    ["e"],
                    ["d", "b", "c", "a"],
                    ["e", "d", "a"],
                    ["b", "a"],
                ],
                [1, 5],
            ),
            ([["c", "d"], ["b", "d", "a"], ["a", "b", "e", "c"], ["c", "a"]], [0, 1, 2]),
            (
                [
                    ["a", "c", "b"],
                    ["e", "d", "b", "c"],
                    ["e", "c"],
                    ["c", "b", "d"],
                    ["d", "e", "c"],
                ],
                [0, 1],
            ),
            ([["a", "d"], ["b"], ["e", "c", "d", "b"], ["c", "b", "d"], ["d", "c"]], [0, 2]),
        ],
    )
    def test_people_indexes(self, favorite_companies: list[list[str]], expected: list[int]):
        result = run_people_indexes(Solution, favorite_companies)
        assert_people_indexes(result, expected)

    @pytest.mark.parametrize(
        "favorite_companies, expected",
        [
            (
                [
                    ["c" + chr(97 + j // 26) + chr(97 + j % 26) for j in range(500 - i)]
                    for i in range(100)
                ],
                [0],
            ),
            (
                [
                    [
                        "u" + chr(97 + i // 26) + chr(97 + i % 26),
                        *("s" + chr(97 + j // 26) + chr(97 + j % 26) for j in range(499)),
                    ]
                    for i in range(100)
                ],
                list(range(100)),
            ),
        ],
    )
    def test_people_indexes_near_limits(
        self, favorite_companies: list[list[str]], expected: list[int]
    ):
        result = run_people_indexes(Solution, favorite_companies)
        assert_people_indexes(result, expected)
