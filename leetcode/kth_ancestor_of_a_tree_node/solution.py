class TreeAncestor:
    # Binary lifting: levels[j][v] is the 2^j-th ancestor of v, or -1
    # Time: O(n log n)
    # Space: O(n log n)
    def __init__(self, n: int, parent: list[int]) -> None:
        self.levels: list[list[int]] = [list(parent)]
        for _ in range(1, n.bit_length()):
            prev = self.levels[-1]
            self.levels.append([-1 if mid == -1 else prev[mid] for mid in prev])

    # Time: O(log n)
    # Space: O(1)
    def get_kth_ancestor(self, node: int, k: int) -> int:
        for bit, level in enumerate(self.levels):
            if k >> bit & 1:
                node = level[node]
                if node == -1:
                    break
        return node
