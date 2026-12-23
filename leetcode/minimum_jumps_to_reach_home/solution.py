class Solution:
    # Time: O(n + max(f, x) + a + b), n = len(forbidden), f = max(forbidden)
    # Space: O(n + max(f, x) + a + b)
    def minimum_jumps(self, forbidden: list[int], a: int, b: int, x: int) -> int:
        limit = max(x, *forbidden) + a + b
        blocked = set(forbidden)
        # A state is (position, whether the last jump was backward).
        seen = {(0, False)}
        frontier = [(0, False)]
        jumps = 0
        while frontier:
            next_frontier: list[tuple[int, bool]] = []
            for position, went_back in frontier:
                if position == x:
                    return jumps
                moves = [(position + a, False)]
                if not went_back:
                    moves.append((position - b, True))
                for state in moves:
                    if 0 <= state[0] <= limit and state[0] not in blocked and state not in seen:
                        seen.add(state)
                        next_frontier.append(state)
            frontier = next_frontier
            jumps += 1
        return -1
