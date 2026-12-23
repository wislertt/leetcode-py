class Solution:
    # Time: O(1)
    # Space: O(1)
    def find_center(self, edges: list[list[int]]) -> int:
        # The center is on every edge, so it is the node the first two edges share
        u, v = edges[0]
        return u if u in edges[1] else v
