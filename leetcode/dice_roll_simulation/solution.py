from collections import deque


class Solution:
    # Time: O(n * faces)
    # Space: O(sum(roll_max))
    def die_simulator(self, n: int, roll_max: list[int]) -> int:
        mod = 1_000_000_007
        total = 1
        ending = [0] * len(roll_max)
        # run_starts[face][0] counts the sequences whose run of face is already at its limit
        run_starts = [deque([0] * limit, maxlen=limit) for limit in roll_max]

        for _ in range(n):
            for face, starts in enumerate(run_starts):
                at_limit = starts[0]
                starts.append((total - ending[face]) % mod)
                ending[face] = (total - at_limit) % mod
            total = sum(ending) % mod

        return total
