class Solution:
    # Time: O(n)
    # Space: O(n)
    def max_depth_bst(self, order: list[int]) -> int:
        n = len(order)
        # Linked list over keys 1..n, with 0 and n + 1 as sentinels of depth 0
        prev = list(range(-1, n + 1))
        nxt = list(range(1, n + 3))
        lower = [0] * (n + 2)
        higher = [0] * (n + 2)
        # Unlinking in reverse leaves each key next to its earlier-inserted neighbors
        for key in reversed(order):
            left, right = prev[key], nxt[key]
            lower[key], higher[key] = left, right
            nxt[left] = right
            prev[right] = left

        depth = [0] * (n + 2)
        for key in order:
            depth[key] = 1 + max(depth[lower[key]], depth[higher[key]])
        return max(depth)
