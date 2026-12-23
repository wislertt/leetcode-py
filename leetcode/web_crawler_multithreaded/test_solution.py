import pytest

from leetcode_py import logged_test

from .helpers import assert_crawl, run_crawl
from .solution import Solution


class TestWebCrawlerMultithreaded:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "urls, edges, start_url, expected",
        [
            (
                [
                    "http://news.yahoo.com",
                    "http://news.yahoo.com/news",
                    "http://news.yahoo.com/news/topics/",
                    "http://news.google.com",
                    "http://news.yahoo.com/us",
                ],
                [[2, 0], [2, 1], [3, 2], [3, 1], [0, 4]],
                "http://news.yahoo.com/news/topics/",
                [
                    "http://news.yahoo.com",
                    "http://news.yahoo.com/news",
                    "http://news.yahoo.com/news/topics/",
                    "http://news.yahoo.com/us",
                ],
            ),
            (
                [
                    "http://news.yahoo.com",
                    "http://news.yahoo.com/news",
                    "http://news.yahoo.com/news/topics/",
                    "http://news.google.com",
                ],
                [[0, 2], [2, 1], [3, 2], [3, 1], [3, 0]],
                "http://news.google.com",
                ["http://news.google.com"],
            ),
            (["http://a.com"], [], "http://a.com", ["http://a.com"]),
            (["http://a.com"], [[0, 0]], "http://a.com", ["http://a.com"]),
            (
                ["http://a.com", "http://a.com/b", "http://a.com/b/c"],
                [[0, 1], [1, 2]],
                "http://a.com",
                ["http://a.com", "http://a.com/b", "http://a.com/b/c"],
            ),
            (
                ["http://a.com", "http://b.com", "http://a.com/c"],
                [[0, 1], [1, 2]],
                "http://a.com",
                ["http://a.com"],
            ),
            (
                ["http://a.com", "http://a.com.evil.com", "http://a.com/x"],
                [[0, 1], [1, 2], [0, 2]],
                "http://a.com",
                ["http://a.com", "http://a.com/x"],
            ),
            (
                ["http://a.com", "http://www.a.com", "http://a.co"],
                [[0, 1], [0, 2]],
                "http://a.com",
                ["http://a.com"],
            ),
            (
                ["http://a.com", "http://a.com/", "http://a.com/home"],
                [[0, 1], [1, 2]],
                "http://a.com",
                ["http://a.com", "http://a.com/", "http://a.com/home"],
            ),
            (
                ["http://a.com/1", "http://a.com/2", "http://a.com/3"],
                [[0, 1], [1, 2], [2, 0]],
                "http://a.com/1",
                ["http://a.com/1", "http://a.com/2", "http://a.com/3"],
            ),
            (
                ["http://a.com", "http://a.com/dup", "http://a.com/other"],
                [[0, 1], [0, 1], [0, 2]],
                "http://a.com",
                ["http://a.com", "http://a.com/dup", "http://a.com/other"],
            ),
            (
                ["http://a.com/1", "http://a.com", "http://a.com/2"],
                [[0, 1], [1, 2]],
                "http://a.com",
                ["http://a.com", "http://a.com/2"],
            ),
            (
                [
                    "http://a.com",
                    "http://a.com/l",
                    "http://a.com/r",
                    "http://a.com/join",
                    "http://a.com/end",
                ],
                [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]],
                "http://a.com",
                [
                    "http://a.com",
                    "http://a.com/end",
                    "http://a.com/join",
                    "http://a.com/l",
                    "http://a.com/r",
                ],
            ),
            (
                ["http://my-site.org/a", "http://my-site.org/b", "http://my.org"],
                [[0, 2], [0, 1]],
                "http://my-site.org/a",
                ["http://my-site.org/a", "http://my-site.org/b"],
            ),
            (
                [
                    "http://news.a.com",
                    "http://b.org",
                    "http://news.a.com/p2",
                    "http://news.a.com/p1",
                    "http://news.a.com/news",
                    "http://b.org/us",
                ],
                [
                    [0, 1],
                    [0, 1],
                    [5, 0],
                    [4, 5],
                    [0, 3],
                    [1, 2],
                    [4, 0],
                    [1, 4],
                    [1, 0],
                    [4, 3],
                    [4, 2],
                    [4, 5],
                ],
                "http://news.a.com/news",
                [
                    "http://news.a.com",
                    "http://news.a.com/news",
                    "http://news.a.com/p1",
                    "http://news.a.com/p2",
                ],
            ),
            (
                [
                    "http://b.org/p1",
                    "http://news.a.com/us",
                    "http://a.com/news",
                    "http://news.a.com/p2",
                    "http://a.com/p1",
                    "http://news.a.com",
                ],
                [
                    [4, 3],
                    [1, 3],
                    [2, 5],
                    [3, 5],
                    [1, 5],
                    [3, 5],
                    [1, 2],
                    [3, 3],
                    [1, 2],
                    [1, 0],
                    [0, 1],
                    [3, 5],
                ],
                "http://news.a.com/us",
                ["http://news.a.com", "http://news.a.com/p2", "http://news.a.com/us"],
            ),
            (
                [
                    "http://news.a.com/news",
                    "http://a.com/p2",
                    "http://news.a.com",
                    "http://b.org/p1",
                    "http://b.org/news",
                    "http://b.org",
                ],
                [
                    [0, 5],
                    [5, 2],
                    [5, 4],
                    [3, 5],
                    [1, 1],
                    [4, 4],
                    [3, 0],
                    [4, 2],
                    [1, 4],
                    [5, 4],
                    [1, 3],
                    [0, 1],
                ],
                "http://b.org/p1",
                ["http://b.org", "http://b.org/news", "http://b.org/p1"],
            ),
            (
                [
                    "http://news.a.com/p2",
                    "http://b.org",
                    "http://news.a.com/p1",
                    "http://b.org/p1",
                    "http://a.com/news",
                    "http://news.a.com/news",
                ],
                [
                    [5, 0],
                    [4, 5],
                    [0, 4],
                    [4, 4],
                    [0, 2],
                    [1, 5],
                    [5, 1],
                    [3, 0],
                    [3, 3],
                    [3, 4],
                    [0, 2],
                    [5, 5],
                ],
                "http://news.a.com/news",
                ["http://news.a.com/news", "http://news.a.com/p1", "http://news.a.com/p2"],
            ),
        ],
    )
    def test_crawl(
        self, urls: list[str], edges: list[list[int]], start_url: str, expected: list[str]
    ):
        result = run_crawl(Solution, urls, edges, start_url)
        assert_crawl(result, expected)

    @pytest.mark.parametrize(
        "urls, edges, start_url, expected",
        [
            (
                [f"http://a.com/{i}" for i in range(1000)],
                [[i, i + 1] for i in range(999)],
                "http://a.com/0",
                sorted([f"http://a.com/{i}" for i in range(1000)]),
            ),
            (
                [f"http://a.com/{i}" for i in range(1000)],
                [[0, i] for i in range(1, 1000)],
                "http://a.com/0",
                sorted([f"http://a.com/{i}" for i in range(1000)]),
            ),
        ],
    )
    def test_crawl_near_limits(
        self, urls: list[str], edges: list[list[int]], start_url: str, expected: list[str]
    ):
        result = run_crawl(Solution, urls, edges, start_url)
        assert_crawl(result, expected)
