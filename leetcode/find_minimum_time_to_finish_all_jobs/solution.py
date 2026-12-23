class Solution:
    # Time: O(n * 2^n * log(s)), s = sum(jobs)
    # Space: O(2^n)
    def minimum_time_required(self, jobs: list[int], k: int) -> int:
        low, high = max(jobs), sum(jobs)
        while low < high:
            limit = (low + high) // 2
            if self._workers_needed(jobs, limit) <= k:
                high = limit
            else:
                low = limit + 1
        return low

    def _workers_needed(self, jobs: list[int], limit: int) -> int:
        # best[mask]: fewest workers for the jobs in mask, then the lightest load of the last one
        best = [(len(jobs) + 1, 0)] * (1 << len(jobs))
        best[0] = (1, 0)
        for mask in range(len(best)):
            workers, load = best[mask]
            for i, job in enumerate(jobs):
                if mask & (1 << i):
                    continue
                fits = load + job <= limit
                candidate = (workers, load + job) if fits else (workers + 1, job)
                best[mask | (1 << i)] = min(best[mask | (1 << i)], candidate)
        return best[-1][0]
