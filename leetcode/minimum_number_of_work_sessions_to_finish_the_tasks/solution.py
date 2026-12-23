class Solution:
    # Time: O(n * 2^n)
    # Space: O(2^n)
    def min_sessions(self, tasks: list[int], session_time: int) -> int:
        # best[mask] = (sessions used, hours in the last one) for the tasks in mask
        best = [(len(tasks) + 1, 0)] * (1 << len(tasks))
        best[0] = (1, 0)
        for mask in range(1, 1 << len(tasks)):
            remaining = mask
            while remaining:
                bit = remaining & -remaining
                remaining ^= bit
                sessions, used = best[mask ^ bit]
                task = tasks[bit.bit_length() - 1]
                if used + task <= session_time:
                    candidate = (sessions, used + task)
                else:
                    candidate = (sessions + 1, task)
                best[mask] = min(best[mask], candidate)
        return best[-1][0]
