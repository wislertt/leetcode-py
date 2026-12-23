class Solution:
    # Time: O(m + n log n) for m pairs and n nodes
    # Space: O(m + n)
    def check_ways(self, pairs: list[list[int]]) -> int:
        adj: dict[int, set[int]] = {}
        for x, y in pairs:
            adj.setdefault(x, set()).add(y)
            adj.setdefault(y, set()).add(x)

        # Ancestors have at least as many relatives, so they come first in this order
        order = sorted(adj, key=lambda node: len(adj[node]), reverse=True)
        if len(adj[order[0]]) != len(adj) - 1:
            return 0

        rank = {node: i for i, node in enumerate(order)}
        ways = 1
        for node in order[1:]:
            parent = max(
                (other for other in adj[node] if rank[other] < rank[node]),
                key=rank.__getitem__,
                default=None,
            )
            if parent is None:
                return 0
            if any(other != parent and other not in adj[parent] for other in adj[node]):
                return 0
            if len(adj[parent]) == len(adj[node]):
                ways = 2
        return ways
