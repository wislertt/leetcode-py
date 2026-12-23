from concurrent.futures import Future, ThreadPoolExecutor
from queue import SimpleQueue


class HtmlParser:
    # Test-harness API: backs the getUrls interface with the url library
    def __init__(self, urls: list[str], edges: list[list[int]]) -> None:
        self.adj: dict[str, list[str]] = {u: [] for u in urls}
        for a, b in edges:
            self.adj[urls[a]].append(urls[b])

    def get_urls(self, url: str) -> list[str]:
        return self.adj[url]


class Solution:
    # Time: O((V + E) * L) each page fetched once and each link's hostname compared, L = URL length
    # Space: O(V * L + E) visited set, fetch queue and the link lists held in finished futures
    def crawl(self, start_url: str, html_parser: HtmlParser) -> list[str]:
        host = start_url[7:].split("/")[0]
        visited = {start_url}
        done: SimpleQueue[Future[list[str]]] = SimpleQueue()

        with ThreadPoolExecutor(max_workers=32) as pool:

            def fetch(url: str) -> None:
                pool.submit(html_parser.get_urls, url).add_done_callback(done.put)

            fetch(start_url)
            pending = 1
            while pending:
                links = done.get().result()
                pending -= 1
                # only this thread touches visited, so it needs no lock
                for link in links:
                    if link in visited or link[7:].split("/")[0] != host:
                        continue
                    visited.add(link)
                    fetch(link)
                    pending += 1
        return list(visited)
