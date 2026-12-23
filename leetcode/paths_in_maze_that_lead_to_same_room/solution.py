class Solution:
    # Time: O(m * sqrt(m)) for m corridors
    # Space: O(m)
    def number_of_paths(self, n: int, corridors: list[list[int]]) -> int:
        del n  # only rooms that appear in a corridor can be on a cycle
        neighbors: dict[int, set[int]] = {}
        for a, b in corridors:
            neighbors.setdefault(a, set()).add(b)
            neighbors.setdefault(b, set()).add(a)
        # Every triangle is found once from each of its three corridors
        return sum(len(neighbors[a] & neighbors[b]) for a, b in corridors) // 3
